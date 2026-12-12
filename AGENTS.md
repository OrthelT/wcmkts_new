# AGENTS.md

This file provides comprehensive guidance for LLM assistants (like Claude Code) when helping developers work with the Winter Coalition Market Stats Viewer codebase.

## Temporary Instruction (remove once implemented)
Add one additional item to the handoff for hit_list page:
- render a column for fits-available on the market and target fits. 

## Project Overview

Winter Coalition Market Stats Viewer is a Streamlit web application for EVE Online market analysis. It provides real-time market data visualization, doctrine analysis, and inventory management tools for the Winter Coalition.
The web app can be found here: https://wcmkts.streamlit.app/
It covers three market hubs (primary, deployment, market3) in one app; `ui/market_selector.py` toggles between them.

**Important:** ESI calls to update market data are handled in a separate repository: https://github.com/OrthelT/mkts_backend

## Pending: `sdetypes` changes at the next production SDE update

Status as of 2026-12-11: **the column is in production** (`PRAGMA table_info(sdetypes)` on the pulled `sdelite2.db` replica lists `is_buildable`). The ORM steps below are still open. Remove this section once they are done.

The SDE builder (`/home/orthel/workspace/eve/sdeupdate`, see its `CLAUDE.md` "November updates") changes the `sdetypes` table in the `sdelite` database. The changes were pushed to the test database (`sdelitetest`) on 2026-11-14 and passed verification. Production (`sdelite2`) receives them on the next `pipeline.py update` run against it.

### What changes in `sdetypes`

1. **New column `is_buildable INTEGER`** (0 or 1, never NULL). 1 means the type is the product of a published manufacturing blueprint and is practical to build. Rules:
   - Always buildable by category: Celestial (2), Material (4), Ship (6, including faction ships), Drone (18), Deployable (22), Starbase (23), Reaction (24), Subsystem (32), Infrastructure Upgrades (39), Sovereignty Structures (40), Orbitals (46), Structure (65), Structure Module (66), Fighter (87).
   - Module (7): Tech I and Tech II only.
   - Charge (8): Tech I, Tech II, structure meta groups, or no meta group. Faction ammunition is 0.
   - Commodity (17): all except Abyssal (mutaplasmids).
   - Implant (20): controlled by `[buildable] implants` in the SDE builder's `settings.toml`. The current value is `"all"`.
   - In the test database 3,419 of 27,424 types are 1.
2. **`metaGroupID` / `metaGroupName` fallback.** CCP omits the meta group for base items without variations. 726 such types (e.g. Tormentor, bombs, Large Micro Jump Drive, 467 implants) change from NULL to `1` / `Tech I`. About 15,300 types (SKINs, commodities, skills, minerals, blueprints) stay NULL.

### Required change in this repo, after production has the column

Do not make this change earlier: `SdeTypes` ORM queries select every mapped column, so mapping a column that production lacks raises `no such column: is_buildable`.

1. Confirm production has the column: `PRAGMA table_info(sdetypes)` on the pulled `sdelite` replica lists `is_buildable`.
2. In `sdemodels.py::SdeTypes`, add the field after `repackagedVolume` and add it to `__repr__`:
   ```python
   is_buildable: Mapped[int] = mapped_column(Integer, nullable=True)
   ```
3. Add `is_buildable` to the `sdetypes` fixtures that create the table by hand (`tests/test_admin_repo.py`, `tests/test_pricer_service.py`) and to the `SdeTypes` rows in `demo_data.py`, where a test or demo page reads the column.
4. Add an entry to `changelog.md`.

### Behavior to check after the production update

- Any filter on `metaGroupID = 1` now matches 726 more types. `services/low_stock_service.py` accepts a `metagroup_id` filter. The Tech II (`= 2`) and Faction (`= 4`) lookups in `repositories/sde_repo.py` are unaffected.
- The Hit List "Source" filter reads `is_buildable` through `SDERepository.get_buildable_flags()` (raw SQL through `read_df()`). Read it the same way elsewhere, per the read convention below.

## Project Structure & Module Organization

### Application Entry Point
- **`app.py`**: Streamlit entry point with page routing to 11 pages across 2 sections ("Market Stats" and "Analysis Tools")

### UI Pages (`pages/` directory)
All pages follow consistent patterns with Streamlit best practices:

1. **`market_dashboard.py`** (🏠 Market Dashboard, default landing page) - Doctrine Ships, Popular Modules, Minerals, and Isotopes tables with pinned `ButtonColumn` icons (📈 Market Stats, ⚔️ Doctrine Status) that call `st.switch_page` from the click callback, so navigation skips the dashboard rerun. `click.row` indexes the data passed to `st.dataframe`, not the visual order after a header sort. Constrained to low-stock doctrine items by default (toggle to view all). KPIs sourced from the marketorders order book (matches Market Stats sell-order value).
2. **`market_stats.py`** (📈 Market Stats) - Primary market data visualization with interactive Plotly charts, market orders, statistics, and historical data. The ISK volume chart's window is a day selector (7/30/60/90/120/365/all, default 30) in Chart Controls; the per-date sum happens in SQL, so the page never loads the full history frame. 30-Day stats expander includes category pills (all/ships/doctrine ships/modules/materials, shuttles excluded from ships) and a daily ISK+volume activity chart.
3. **`doctrine_status.py`** (⚔️ Doctrine Status) - Doctrine fit status tracking with stock levels, costs, and market availability. Supports `module_id` query param for module-filtered deep links from the dashboard.
4. **`doctrine_report.py`** (📝 Doctrine Report) - Detailed doctrine analysis and reporting
5. **`low_stock.py`** (⚠️ Low Stock) - Low inventory alerting system with category filtering
6. **`build_costs.py`** (🏗️ Build Costs) - Manufacturing cost analysis sourced from the synced `buildcost.db` catalog with structure/rig configuration and industry indices
7. **`builder_helper.py`** (🛠️ Builder Helper) - Per-item manufacturing profitability table with ROI, ISK/hour, 30-day profit, and turnover, plus market-supply columns (current stock, days of cover, doctrine `target_qty`, and a suggested build `need`). Price-basis toggle (30-day avg / current) and stock filters (min-days / below-target / doctrine-only). Selected rows export to an EVE-Multibuy `st.code` block and CSV. Sourced from synced builder-cost catalog.
8. **`downloads.py`** (📥 Downloads) - Centralized CSV export for market data, doctrine fits, low stock items, and SDE tables. Uses Streamlit's callable pattern for lazy data loading.
9. **`pricer.py`** (💰 Pricer) - Item and fitting price calculator similar to [Janice](https://janice.e-351.com/). EFT input renders a Janice-style fit availability hero (focal fits-available count, bottleneck callout, faction-equivalent aggregation toggle); tab- or space-separated multibuy renders a per-item grid with local + Jita totals. Both tables show each item's doctrine target (`DoctrineRepository.get_target_quantities()`, attached to `PricedItem.target_qty` at pricing time) and local stock as a percent of that target, behind a "Show Doctrine Targets" checkbox (default on). `st.pills` row filters (`apply_row_filters()`, selected filters combine with AND): below target, and local sell above `[pricer] above_jita_pct` (default 120) percent of Jita sell on the multibuy table. A filter is offered only while its columns are shown; add later filters as new pill ids there. Failed lookups stay distinguishable from empty data: `get_local_prices()` returns no entry for a failed read (stock unknown, percent blank), and a failed target lookup sets `PricerResult.targets_unavailable`, which hides the target columns and the below-target pill behind a warning. `set_active_market()` discards `pricer_result` on a hub switch.
10. **`import_helper.py`** (Import Helper) - A visualisation tool to discover items with significantly larger price margin compared with Jita sell. Helps importers quickly spot price hikes to undercut.
11. **`hit_list.py`** (🎯 Hit List) - Doctrine restock list for the active hub: one row per item used by a doctrine fit, with the quantity needed to reach its doctrine target, the quantity needed to hold N days of sales (`[hit_list] coverage_day_options`, default 14), and the ships whose fits use it. In-page filters: doctrine, fit, item search, category pills, a "Show" control (needs restock / below target / under N days / all), and a "Source" control (All / Buildable / Faction/Meta) that splits items on `sdetypes.is_buildable`: Buildable is 1, Faction/Meta is 0 (faction, deadspace, named meta items, boosters, ice products), and an item with no flag appears only under All. A doctrine or fit filter recomputes the target from the fits in view (the largest `fit_qty × ship_target` among them), so the list answers "what does this doctrine need". Row selection (`st.dataframe(on_select="rerun")`) narrows the shopping list (EVE-Multibuy `st.code` block + CSV, quantity basis: larger of both / to target / N-day cover) and fills the fit breakdown table. The stock-band icons reuse the Pricer bands (`[pricer]`, `[pricer.stock_icons]`). Failed reads stay distinguishable from empty data: unreadable stock raises `HitListUnavailable` (error, no table), unavailable 30-day sales hide the coverage columns behind a warning, and an unreadable `is_buildable` (e.g. an SDE replica that predates the column) hides the "Source" control behind a warning.
12. **`admin.py` and `admin_doctrines.py`** - Admin interfaces for watchlist and doctrine management (currently disabled during the pyturso migration; re-enabling requires a local-write-plus-push redesign).

### Core Modules

**Database Layer:**
- **`config.py`**: DatabaseConfig class managing SQLite connections with pyturso pull-based Turso cloud sync
  - Uses a per-alias lock (`_sync_lock(alias)`) to serialize sync operations on the same replica; SQLite handles reader concurrency
  - Manages 5 databases: one per market hub (`wcmktnewkeep`, `wcmktnorth`, `wcmktbkg`), plus `sde` (static data) and `build_cost` (manufacturing)
  - `sync()` returns `SyncResult` (bool-compatible via `__bool__`, truthy == `ok`) -- callers handle UI feedback and targeted cache invalidation
  - Methods: `integrity_check()`, `sync(force_rebuild=False)`, `get_most_recent_update()`
- **`models.py`**: SQLAlchemy ORM models using modern `mapped_column()` syntax
  - MarketStats, MarketOrders, MarketHistory, Doctrines, ShipTargets, DoctrineFits, ModuleEquivalents, etc.
- **`sdemodels.py`**: SDE (Static Data Export) ORM models for InvTypes, InvGroups, InvCategories, Localization
- **`build_cost_models.py`**: Manufacturing models for Structures, StructureRig, IndustryIndex, Rigs. `structures` carries `has_manufacturing_plant` / `has_capital_shipyard` / `has_supercapital_shipyard` / `is_open` flags (imported by the backend's `add-structure`); `BuildCostService.module_flags_for_group()` maps an item's group to the flags that can build it, and `BuildCostService.get_structures()` (used by both the page and the cost requests) also drops `settings.toml [build_costs].no_capital_structure_ids` from standard capital builds. `rig_1..rig_3` are deprecated in favor of `structure_rigs` and will be dropped by the backend

**Pricer Module (`parser/` directory):**
- **`parser.py`**: Input parsing for EFT fittings and tab-separated item lists (contributed open source code)
- **`model.py`**: Data models for the parser
- **`sample_eft-fit.txt`**: Example EFT fitting for testing
- **`items.txt`**: Sample tab-separated item list for testing

**Service Layer (`services/` directory):**
- **`services/doctrine_service.py`**: DoctrineService and FitDataBuilder for doctrine fit aggregation
- **`services/market_service.py`**: MarketService for 30-day metrics, ISK volume calculations, and Plotly chart creation. ISK volume arrives pre-aggregated per date from `MarketRepository.get_isk_volume_by_date()`; the service only re-groups it into weeks/months/years
- **`services/build_cost_service.py`**: BuildCostService for stored build-cost catalog browsing and per-item snapshot summaries
- **`services/builder_helper_service.py`**: BuilderHelperService for the Builder Helper profitability table — joins synced `buildcost.db` catalog with watchlist metadata and market prices; supports 30-day-avg / current price-basis toggle and computes market-supply columns (current stock, days of cover, doctrine `target_qty` via `DoctrineRepository.get_target_quantities()`, and a `min_days`-aware build `need` from the pure `_compute_need()` helper)
- **`services/hit_list_service.py`**: HitListService for the Hit List page. `get_fit_requirements()` joins `DoctrineRepository.get_all_fits()` to `get_all_targets()` (one row per fit and item, `required_qty = fit_qty × ship_target`); the pure `build_hit_list()` collapses those rows to one per item with `need_target`, `need_coverage` (30-day average daily volume × coverage days, rounded up, minus stock) and `need_max`; `build_fit_breakdown()` lists the fits behind selected items. Stock includes equivalent modules when `[module_strategy] use_equivalent` is on, as on Low Stock. Sales are always read for every doctrine item, so each filter scope shares one cached 30-day volume query. `is_buildable` comes from `SDERepository.get_buildable_flags()` (one cached read of every flagged type); `HitList.buildable_known` is False when that read fails or returns nothing
- **`services/price_service.py`**: JitaPriceService with provider chain (DB cache → Fuzzwork → Janice) for Jita price lookups with caching. Sole entry point is `get_jita_prices()`: a list of type ids returns `dict[TypeID, PriceResult]`, and a single type id returns its `PriceResult`. A lookup that hit a network error has `PriceResult.retryable` set and is not cached.
- **`services/pricer_service.py`**: PricerService orchestrates EFT/multibuy parsing, SDE resolution, Jita + local market lookups, fit availability computation (via `compute_fit_availability`), and doctrine cross-references for the Pricer page
- **`services/low_stock_service.py`**: LowStockService for low stock analysis with filtering (categories, doctrines, fits, tech2/faction items)
- **`services/import_helper_service.py`**: ImportHelperService for computing local-vs-Jita price comparisons including shipping cost, profit margin, 30-day turnover, and capital utilisation
- **`services/categorization.py`**: ConfigBasedCategorizer for ship role categorization via Strategy pattern
- **`services/selection_service.py`**: SelectionService for managing item selections on doctrine pages with sidebar rendering
- **`services/module_equivalents_service.py`**: ModuleEquivalentsService for looking up equivalent/interchangeable faction modules and calculating aggregated stock levels
- **`services/type_resolution_service.py`**: TypeResolutionService for type name/ID resolution with SDE + Fuzzworks/ESI API fallbacks
- **`services/type_name_localization.py`**: Applies localized item/ship names to DataFrames using SDE translations; skips work when language is English

**Domain Models (`domain/` directory):**
- **`domain/models.py`**: Core models: `FitItem`, `FitSummary`, `ModuleStock`, `Doctrine`
- **`domain/enums.py`**: `StockStatus`, `ShipRole` enums with display formatting
- **`domain/converters.py`**: Centralized `safe_int()`, `safe_float()`, `safe_str()` type conversion
- **`domain/pricer.py`**: Domain models including `PricedItem`, `PricerResult`, `FitAvailabilitySummary`, `ItemAvailability`, and `InputFormat` enum for EFT vs multibuy detection. `FitAvailabilitySummary` derives `bottleneck_items`, `counted_item_count`, `used_equivalents`, and `stock_unknown_count` as `@property` from `items`.
- **`domain/doctrine_names.py`**: Passthrough for doctrine name resolution; DB-backed lookup lives in `DoctrineRepository`
- **`domain/market_config.py`**: `MarketConfig` frozen dataclass representing a market hub's configuration (key, name, short_name, region_id, database_alias)

**UI Components (`ui/` directory):**
- **`ui/popovers.py`**: Reusable market data popover components with item images, market stats, Jita prices, and doctrine usage. Pass pre-fetched `jita_prices` dict to avoid per-popover API calls (Jita fetching is disabled by default). Pass a `doctrine_usage` map from `services.doctrine_service.build_doctrine_usage(raw_df)` for the "Used In Fits" section; the popover runs no doctrine query of its own
- **`ui/formatters.py`**: Pure formatting functions for prices, percentages, image URLs
- **`ui/column_definitions.py`**: Streamlit column_config definitions for data tables; supports localized column headers via `get_doctrine_report_column_config(language_code)` and friends
- **`ui/i18n.py`**: Lightweight UI translation system with ~132 keys covering navigation, labels, tooltips, and column headers across 8 languages (EN, ZH, DE, FR, RU, ES, JP, KR). Used via `translate_text(language_code, key)`.
- **`ui/market_selector.py`**: Sidebar pill toggle for switching between market hubs; returns active `MarketConfig`

**Initialization & State:**
- **`init_db.py`**: Database initialization with path verification and auto-sync for missing files. Bootstraps the aliases it is given (the active hub + `SHARED_ALIASES`, via `pages/components/db_refresh.aliases_to_initialize()`) concurrently; inactive hubs are left to `ensure_market_db_ready()`
- **`sync_state.py`**: Updates session state with local/remote database update times for sync tracking (uses `ss_set()`)
- **`settings_service.py`**: Module-level settings cache (stdlib only, no Streamlit dependency). Lives at root level, not in `services/`, to avoid circular imports
- **`logging_config.py`**: Centralized logging setup with rotating file handlers to `./logs/`
- **`state/language_state.py`**: Manages active UI language in session state and URL query parameter (`?lang=xx`) for bookmarkable language links
- **`state/market_state.py`**: Manages the active market hub selection in session state; clears market-specific services and caches on hub switch

### Local Databases

Five synced SQLite replicas: one per market hub — **`wcmktnewkeep.db`** (primary),
**`wcmktnorth2.db`** (deployment), **`wcmktbkg.db`** (market3) — plus
**`sdelite.db`** (EVE Static Data Export, lightweight) and **`buildcost.db`** (manufacturing).
Schemas are defined in `models.py`, `sdemodels.py`, and `build_cost_models.py`.

Non-obvious: `sdelite.db.localizations` holds ~210k localized item names for 8 languages
(de, en, es, fr, ja, ko, ru, zh), accessed via `SDERepository.get_localized_name()` /
`get_localized_names()` / `get_all_translations()`. It falls back to English for the ~20
items with no translation in the requested language.

## Database Architecture

### Turso Embedded Replica Pattern

The application uses Turso's embedded-replica pattern for optimal performance:
- Local SQLite databases (per-hub market DBs, `sdelite.db`, `buildcost.db`) provide fast reads
- **Sync-dialect rule:** `DatabaseConfig.engine` opens the `sqlite+turso_sync` dialect whenever Turso credentials are present -- never the plain `sqlite+turso` dialect, which auto-checkpoints the WAL at 1000 frames and destroys the baseline `pull()` needs. Without credentials, `engine` degrades to a read-only local SQLite connection instead (never the sync dialect with no remote configured).
- Synchronization is pull-based via the `pyturso` library: `sync()` opens a `turso.sync` connection and calls `pull()` (a real network round-trip each time -- there is no separate lightweight "check" step)
- Sync serialized via a per-alias `threading.Lock` (`_sync_lock(alias)`), so different databases can sync in parallel while two threads never mutate the same replica's files. SQLite handles its own reader concurrency
- Integrity checks with `PRAGMA integrity_check` after sync; a failed check triggers one nuke + fresh-bootstrap retry
- Malformed database auto-recovery in `BaseRepository.read_df()`: local read -> on malformed-class error, `db.sync()` + retry -> still malformed and `integrity_check()` fails, `db.sync(force_rebuild=True)` (removes the replica, then bootstraps fresh) + retry -> raise. Turso is the durable copy; there is no local backup to fall back to
- `sync()` returns `SyncResult` (bool-compatible via `__bool__`, truthy == `ok`) -- callers handle UI feedback (toasts) and targeted cache invalidation

**Note:** Market data updates come from the separate backend repository (mkts_backend) which handles ESI API calls and populates the Turso remote database. This frontend application only reads and syncs from Turso.

### Database Configuration

Databases are managed via the `DatabaseConfig` class in `config.py`. Each instance represents one named database (alias-based):
```python
from config import DatabaseConfig

mkt_db = DatabaseConfig("wcmktnewkeep")  # wcmktnewkeep.db — primary market data
sde_db = DatabaseConfig("sde")           # sdelite.db — static data
bc_db  = DatabaseConfig("build_cost")    # buildcost.db — manufacturing

# Access engine
engine = mkt_db.engine        # SQLAlchemy engine (local file)

# Pull from Turso — returns SyncResult (bool-compatible); caller handles UI feedback
ok = mkt_db.sync()

# Check integrity
mkt_db.integrity_check()

# CLI sync (from terminal)
# uv run python config.py wcmktnewkeep
```

## Development Guidelines

### Data Integrity Rule
**Never return incorrect data. Return no data rather than defaulting to the wrong data. We NEVER lie to the user.**

If a context lookup fails (e.g. active market key, hub selection, language), return empty results (`pd.DataFrame()`, `None`, `[]`) and log at ERROR — do not silently fall back to a default that serves data from a different context. Users make real decisions based on this data. Empty results are obviously wrong and prompt investigation; wrong data looks correct and causes harm silently.

The only acceptable default is when the context module is genuinely unavailable (`ImportError` in test/CLI environments), not as a catch-all for unexpected runtime errors.

### Global Configuration Rule
**For global configuration parameters, always use the `settings.toml` → `settings_service` path unless there is a strong reason to configure it separately.** Do not introduce a parallel config mechanism (a hard-coded constant, a second mapping, an env-only switch) when the value belongs alongside the rest of app config. Parallel mechanisms drift: the config the app reasons about and the config that actually drives behavior diverge, and the gap is invisible until something silently breaks.

Concretely, a config value should have a single source of truth that every consumer reads. For market hubs this means `DatabaseConfig` resolves Turso credentials from the same `MarketConfig.turso_secret_key` the rest of the app reads (see `config._resolve_turso_section`), rather than a separate `{alias}_turso` convention that can disagree with the market config. Add a `SettingsService` accessor for new global params; don't scatter `settings_dict[...]` reads or second copies of a default.

**Define a shared display attribute once.** If an attribute should look the same everywhere it appears and we may want to change it, define it in one place and have every use read from there. Do not repeat it in each place that uses it. Example: the Pricer stock bands, their cell colours, and their coloured icons (🔴🟠🟢) are set in `settings.toml` (`[pricer]`, `[pricer.stock_colors]`, `[pricer.stock_icons]`). `ui/stock_target.py` builds the band legend from those values; it is not stored as a string in each of the 8 i18n language tables. Translate only words: a string with no words, such as an icon legend, does not belong in `ui/i18n.py`.

### Coding Style
- Max line length 100 (wider than ruff's default 88)
- **Logging**: Use `logging` module with `logging_config.py`; avoid `print()` in production code

### Database Operations

**Best Practices:**
- Access data through repository and service layers, not direct `DatabaseConfig`
- Implement proper error handling and logging
- Use targeted cache invalidation after sync (e.g., `invalidate_market_caches()`), not global `st.cache_data.clear()`

#### Read Convention: raw SQL via `text()`, executed through `read_df()`

This app is **read-only analytics**: its job is `SELECT … GROUP BY` feeding pandas
DataFrames. We deliberately do **not** use the SQLAlchemy ORM for reads — the
ORM's value (identity map, unit-of-work, lazy relationships, change tracking) is
about object writes and graphs, none of which apply when the output is a
DataFrame. The ORM models in `models.py` / `sdemodels.py` / `build_cost_models.py`
exist for **schema definition/seeding** (`demo_data.py`), the **one write path**
(`admin_repo.py`'s `sqlite_insert(Watchlist)`), and as living schema docs — not
for queries. Don't grow ORM into reads.

The convention for every read is:

1. Express the query as raw SQL with `sqlalchemy.text(...)`.
2. Use **named** params, and `bindparam("ids", expanding=True)` for `IN` clauses
   (never string-interpolate values into SQL).
3. Execute it through **`BaseRepository.read_df()`** — the single chokepoint that
   provides malformed-DB recovery via sync-and-retry, escalating to a forced
   rebuild when the replica stays corrupt. A bare
   `db.engine.connect()` + `pd.read_sql_query` gets **none** of that resilience,
   so a corrupt local `.db` makes those queries throw "no such table" instead of
   self-healing.

```python
from sqlalchemy import text, bindparam
from config import DatabaseConfig
from repositories.base import BaseRepository

# CORRECT — raw SQL through read_df() (malformed-DB recovery included)
repo = BaseRepository(DatabaseConfig("wcmktnewkeep"))
query = text(
    "SELECT type_id, min_price FROM marketstats WHERE type_id IN :ids"
).bindparams(bindparam("ids", expanding=True))
df = repo.read_df(query, params={"ids": [34, 35]})

# Or, preferred at call sites, a cached repository method
from repositories import get_market_repository
df = get_market_repository().get_all_stats()  # cached DataFrame
```

```python
# AVOID — bypasses read_df(), so no malformed-DB recovery
with DatabaseConfig("wcmktnewkeep").engine.connect() as conn:
    df = pd.read_sql_query(query, conn, params={"ids": [34, 35]})
```

> **Known drift (future refactor):** many existing read sites still use the
> bare-`engine.connect()` form. See `docs/read_df_consolidation.md` for the full
> inventory and migration plan. New reads should follow the convention above.

### Performance Considerations

- **Caching**: Use `@st.cache_data` for volatile data with TTL tiers (600s/1800s/3600s). Use `@st.cache_resource` for immutable data (SDE lookups, no TTL)
- **Background cache refresh**: Replica-backed caches on render paths use `refresh_mode="background"`, so a TTL expiry serves the expired entry while a worker thread recomputes it. This is safe only because TTL expiry never brings new data: a sync that changes a replica clears the caches (`refresh_market_caches()` / `invalidate_build_cost_caches()`), and the next read recomputes in the foreground. The clear is driven by `config.replica_version(alias)`, which `sync()` increments whenever a pull changes the replica: `clear_caches_for_changed_replicas()` in `pages/components/db_refresh.py` runs on every page run and covers every sync caller (`check_db()`, `read_df()` recovery, bootstrap). Session-state copies of replica data (`DoctrineService._cached_result`, doctrine_status `rendered_export_data`) store the version they were built from and rebuild on mismatch. Add background mode only to a cache that sync invalidation clears (`tests/test_cache_refresh_mode.py` enforces this). Pass a concrete `db_alias`: the worker thread has no session state, so `DatabaseConfig("wcmkt")` would resolve to the primary hub
- **Database connections**: Use `@st.cache_resource` for database engines
- **Cache invalidation**: Use targeted invalidation (e.g., `invalidate_market_caches()`) after sync, not global clears
- **Connection pooling**: DatabaseConfig manages connection pooling automatically
- **Malformed DB recovery**: Built into `BaseRepository.read_df()` and repository `_impl()` functions
- **Lazy download generation**: Use `st.download_button(data=callable)` pattern for on-demand data generation. Pass a function reference (not the result) to defer data loading until user clicks download. See `pages/downloads.py` for examples.
- **Keyed fragment reruns**: A control that changes only one section calls `st.rerun("<fragment key>")` from its `on_change`, so only that fragment reruns: doctrine_status `selection_panel`, market_stats `isk_chart` + `isk_table`, pricer `pricer_results`. The keyed fragment must have rendered in the last full run, or `st.rerun()` raises. Because the rest of the page does not run, the callback must update any state the fragment reads
- **No `iterrows()` on render paths**: building a Series per row costs far more than the cached reads. In builder_helper and low_stock it was 85–90% of a filter change (about 350 ms and 790 ms; now about 43 ms and 72 ms). Use vectorized pandas, or iterate `df.to_dict("records")` when per-row Python logic is needed. Profile before adding a cache: a cache hides this cost, and it needs sync invalidation
- **Batch API fetching for popovers**: Streamlit popover content executes on every page rerun even when closed. Avoid API calls inside popovers by batch-fetching data before render loops. See `prefetch_popover_data()` in `pages/doctrine_status.py` for the pattern.

### Data Synchronization

- **Manual sync**: Available via sidebar button in Streamlit UI
- **Automatic sync**: Not configuration-scheduled. `maybe_run_check()` in `pages/components/db_refresh.py` polls on Streamlit reruns and calls `check_db()` for any alias whose last check is more than **600 s** old, so the cadence follows session activity. Nothing in `settings.toml` tunes it. The timestamps (`_last_check_by_alias`) are **per-alias and process-wide**, not per-session: the replica is a process-wide file, so a new browser session inherits an existing check instead of repeating it. Only the **active** market hub plus `[sync] periodic_sync_aliases` are checked (`aliases_to_check()`); an inactive hub has no timestamp, so switching to it triggers its check at once. Every market-aware page reaches `maybe_run_check()` through `ensure_active_market_fresh()` (`pages/components/db_refresh.py`) — call that, not `init_db.ensure_market_db_ready()`, or the page will serve a hub it never pulled
- **Sidebar countdown**: An *estimate*, not a schedule. `state/sync_state.py` (`_UPDATE_INTERVAL_MINUTES = 60`) adds 60 minutes to the last `updatelog` timestamp to guess when the **backend** next publishes. It schedules no frontend sync and is tied to no fixed minute past the hour
- **Programmatic sync**: Use `DatabaseConfig.sync()` method
- **Integrity validation**: `PRAGMA integrity_check` runs after a sync that actually changed the replica (a pull with new data, or a fresh bootstrap). A pull reporting `changed=False` moved no bytes, so `sync()` returns early and skips the check — verifying a 147 MB file that nothing wrote to cost ~2.4 s per check. Corruption arriving from outside sync is still caught: `_ensure_replica_consistency()` nukes an unreadable replica on the next sync, and `BaseRepository.read_df()` rebuilds it when a read actually fails
- **Rebuild-on-corruption**: `BaseRepository.read_df()` auto-recovers a malformed local DB by calling `sync()` (whose state machine nukes and re-bootstraps the replica) and retrying the read. If the retry is still malformed, `read_df()` runs `integrity_check()`; a failing check means the replica really is corrupt, so it calls `sync(force_rebuild=True)` — which removes the replica under the alias lock and bootstraps fresh — and retries once more. That escalation is required because `sync()`'s state machine only proves the replica *opens*: corruption confined to a data page leaves `sqlite_master` readable, so `_ensure_replica_consistency()` preserves the file and an unchanged pull returns through the no-change fast path with no integrity check. Gating on `integrity_check()` keeps a caller bug (`no such table` against a sound replica) from re-downloading the whole database. There are no local `.bak` files: Turso holds the durable copy, so the rebuild is the recovery. The rebuild pull can take ~20 s, so `read_df()` shows a "Rebuilding local database" spinner while it runs
- **Cold-start safety**: `init_db.py` validates database *content* (not just file existence) via `verify_db_content()`. Invalid files (empty, corrupt, or old libsql-era replicas without a matching pyturso `-info` sidecar) are never deleted by `init_db` itself — `sync()` removes them under that alias's sync lock (via `_ensure_replica_consistency()`, which also nukes a paired `.db` with no user tables) and re-bootstraps. Bootstrap is single-flight: `_INIT_LOCK` in `init_db.py` serializes concurrent sessions so a second cold-starting session can't clobber the first session's in-flight sync; later entrants re-verify and skip completed work. Within one call the requested aliases bootstrap in a `ThreadPoolExecutor` — the pulls are network-bound and each takes only its own alias's sync lock, so a cold container waits for the slowest pull rather than their sum, and only the active hub plus `SHARED_ALIASES` are pulled at all. `sync()` validates credentials before opening a `turso.sync` connection and cleans up artifacts (`.db`, `-shm`, `-wal`, `-info`, `-changes`, `-wal-revert`) on failure.

**Important:** This application does NOT write market data. Market data updates are handled by the separate backend repository (mkts_backend) which calls ESI APIs and updates the Turso remote database.

**Critical:** Databases must only be created through `DatabaseConfig.sync()`. Opening a `turso.sync` connection creates the local `.db` file as a side effect before syncing — if sync fails, the empty file will pass naive existence checks and cause "no such table" errors. Never use `os.path.exists()` alone to determine if a database is initialized; always check for actual table content.

## Testing Guidelines

### Framework
- **Test framework**: pytest with pytest-cov for coverage
- **Test location**: `tests/` directory with files named `test_*.py`
- **Running tests**: `uv run pytest -q` or `uv run pytest --cov`

### What to Test
- Repository `_impl()` functions: mock the SQLAlchemy engine with `MagicMock()`
- Services: mock the repository, use `patch()` for HTTP calls
- Data shape/columns validation
- Query correctness and error handling
- Sync operations and integrity checks

### Current Test Coverage
The test suite covers repositories, services, database config, i18n, parser, pricer/fit-availability, and infrastructure:
- 914 tests passing (`uv run pytest -q`)

## Commit & Pull Request Guidelines

### Commit Messages
Follow Conventional Commits format:
- `feat:` - New features
- `fix:` - Bug fixes
- `docs:` - Documentation changes
- `refactor:` - Code refactoring
- `chore:` - Maintenance tasks
- `test:` - Test additions/changes

Keep commits focused and use imperative mood (e.g., "add feature" not "added feature")

### Pull Requests
Include in PR description:
- Clear summary of changes
- Linked issues (if applicable)
- Steps to validate/test
- Screenshots/GIFs for UI changes
- Notes on any database schema or configuration impacts
- Performance implications (if any)

## Troubleshooting

### Database Connection Issues
- **Local files missing**: Run `init_db.py` to initialize databases
- **Sync failures**: Check Turso credentials in `.streamlit/secrets.toml`
- **Integrity errors**: DatabaseConfig will auto-recover with `integrity_check()` and sync
- **Malformed database**: Repository functions auto-detect and recover via the `read_df()` ladder — sync-and-retry, then a forced fresh bootstrap when `integrity_check()` confirms the replica is still corrupt
- **Connection errors**: Review logs in `logs/` directory
- **Empty db file on cold start**: Opening a `turso.sync` connection creates the `.db` file before syncing. If credentials are missing or sync fails, the empty file persists and causes "no such table" errors on subsequent runs. `init_db.py` detects this via `verify_db_content()` and re-runs `sync()`, which removes the invalid files under that alias's sync lock before re-bootstrapping. If `.db-info` exists alongside an empty `.db`, it indicates a prior interrupted sync.
- **Credential naming mismatch**: Database aliases in `[db_paths]` (e.g., `sde`, `build_cost`) may not match Turso secret section names (e.g., `sdelite_turso`, `buildcost_turso`). Use `[db_turso_keys]` in `settings.toml` to map aliases to their correct secret section names. When adding a new database, ensure its turso key is either `{alias}_turso` or has an override in `[db_turso_keys]`.

### Performance Issues
- **Slow queries**: Use targeted cache invalidation (e.g., `invalidate_market_caches()`)
- **Outdated data**: Check database sync status and last update time
- **Memory usage**: Monitor during large data operations, consider pagination

### Data Quality Issues
- **Missing data**: Check if backend repository (mkts_backend) is running and updating remote DB
- **Incorrect prices**: Verify Jita prices are current, check Fuzzworks API fallback
- **Missing types**: Check SDE database is current and complete

## Security & Configuration Tips

- **Secrets management**: Store Turso URLs/tokens in `.streamlit/secrets.toml`; NEVER hard-code
- **Environment variables**: `.env` supported via `python-dotenv`
- **Git hygiene**: Database files and their pyturso sidecars (`.db`, `-shm`, `-wal`, `-info`, `-changes`, `-wal-revert`) and logs (`*.log`) are git-ignored — all covered by the `*.db*` pattern in `.gitignore`
- **API keys**: ESI API is public, but rate-limit aware code is in backend repo
- **Authentication**: Turso auth tokens required for remote sync

## Architecture Summary

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                              Streamlit Frontend (app.py)                               │
│  ┌──────────┬──────────┬──────────┬──────────┬──────────┬───────────┬───────────────┐ │
│  │ Market   │ Doctrine │ Doctrine │ Low      │ Build    │ Downloads │ Pricer        │ │
│  │ Stats    │ Status   │ Report   │ Stock    │ Costs    │           │               │ │
│  └────┬─────┴────┬─────┴────┬─────┴────┬─────┴────┬─────┴─────┬─────┴───────┬───────┘ │
│       └──────────┴──────────┴──────────┴──────────┴───────────┴─────────────┘         │
│                                        │                                               │
│                              services/ + repositories/                                 │
└───────────────────────────────────────┬───────────────────────────────────────────────┘
                                        │
                                        ▼
┌─────────────────────────────────────────────────────────────┐
│              DatabaseConfig (config.py)                     │
│  5 replicas: one per market hub (wcmktnewkeep,               │
│  wcmktnorth, wcmktbkg), plus sdelite and buildcost           │
│       │ Sync (pyturso pull, per-alias _sync_lock)           │
└───────┼─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────┐
│           Turso Cloud Database (Remote)                     │
│                                                             │
│  Updated by: mkts_backend repo (ESI API calls)             │
│  https://github.com/OrthelT/mkts_backend                   │
└─────────────────────────────────────────────────────────────┘
```

**Data Flow:**
1. Backend repo (mkts_backend) fetches market data from ESI API
2. Backend updates Turso remote database
3. Frontend (this repo) syncs from Turso to local SQLite files
4. Streamlit pages query local databases via services and repositories
5. `_sync_lock(alias)` serializes sync operations per replica; SQLite handles reader concurrency

**Key Principles:**
- Frontend is read-only for market data. The `industry_index` ESI cache was the
  one exception (a write into the synced `build_cost` replica); it now lives in
  the local-only, never-synced `streamlit_cache.db`, so there is no exception
  left for market data (see `repositories/build_cost_repo.py`). The admin
  watchlist/doctrine write path (`admin_repo.py`) is separate and currently
  disabled in the UI -- see the deferred local-write-plus-push redesign above.
- Local SQLite replicas provide fast reads
- Turso sync provides data freshness
- Targeted cache invalidation after sync (market caches only)
- Automatic recovery from database corruption
- Separation of concerns: backend handles ESI, frontend handles UI/analysis

### Layered Architecture & Module Dependencies

The codebase follows a strict layered architecture. Dependencies must flow **downward only** - upper layers may import from lower layers, but never the reverse.

```
┌─────────────────────────────────────────────────────────────┐
│  PRESENTATION LAYER                                         │
│  pages/              → Streamlit pages (UI entry points)    │
│  app.py              → Application entry point              │
└─────────────────────────────────────────────────────────────┘
                              │ imports from ↓
┌─────────────────────────────────────────────────────────────┐
│  STATE LAYER (Presentation)                                 │
│  state/              → Session state management             │
│    session_state.py  → ss_get, ss_has, ss_init utilities    │
│    service_registry.py → get_service singleton management   │
│    language_state.py → active language + URL query param    │
│    market_state.py   → active market hub + cache cleanup    │
└─────────────────────────────────────────────────────────────┘
                              │ imports from ↓
┌─────────────────────────────────────────────────────────────┐
│  UI LAYER                                                   │
│  ui/                 → Formatting, column configs, display  │
│    formatters.py     → Pure formatting functions            │
│    column_definitions.py → st.column_config definitions     │
└─────────────────────────────────────────────────────────────┘
                              │ imports from ↓
┌─────────────────────────────────────────────────────────────┐
│  SERVICE LAYER                                              │
│  services/           → Business logic orchestration         │
│    doctrine_service.py   → FitDataBuilder, DoctrineService  │
│    market_service.py     → MarketService, chart creation    │
│    build_cost_service.py → BuildCostService, stored costs   │
│    price_service.py      → Price fetching with fallbacks    │
│    categorization.py     → Ship role categorization         │
│    + pricer, low_stock, selection, equivalents, type_resolution │
└─────────────────────────────────────────────────────────────┘
                              │ imports from ↓
┌─────────────────────────────────────────────────────────────┐
│  REPOSITORY LAYER                                           │
│  repositories/       → Database access abstraction          │
│    base.py           → BaseRepository with read_df()        │
│    doctrine_repo.py  → DoctrineRepository                   │
│    market_repo.py    → MarketRepository                     │
│    market_orders_repo.py → MarketOrdersRepository           │
│    build_cost_repo.py → BuildCostRepository                 │
│    sde_repo.py       → SDERepository                        │
└─────────────────────────────────────────────────────────────┘
                              │ imports from ↓
┌─────────────────────────────────────────────────────────────┐
│  DOMAIN LAYER                                               │
│  domain/             → Core business models (no deps)       │
│    models.py         → FitItem, FitSummary, ModuleStock     │
│    enums.py          → StockStatus, ShipRole                │
│    converters.py     → Type conversion utilities            │
└─────────────────────────────────────────────────────────────┘
                              │ imports from ↓
┌─────────────────────────────────────────────────────────────┐
│  INFRASTRUCTURE LAYER                                       │
│  config.py           → DatabaseConfig, _sync_lock(alias)    │
│  models.py           → SQLAlchemy ORM models                │
│  settings_service.py → Centralized settings (stdlib only)   │
└─────────────────────────────────────────────────────────────┘
```

**Dependency Rules (CRITICAL):**

| Layer | May Import From | Must NOT Import From |
|-------|-----------------|----------------------|
| `pages/` | `state/`, `ui/`, `services/`, `domain/`, `repositories/` | - |
| `state/` | `streamlit`, `typing`, `domain/` (type hints only) | `services/`, `repositories/`, `ui/`, `pages/`, `config` |
| `ui/` | `domain/` only | `services/`, `pages/`, `app.py`, `state/` |
| `services/` | `repositories/`, `domain/`, `config` (NO streamlit†) | `ui/`, `pages/` |
| `repositories/` | `domain/`, `config`, `models` (NO streamlit†) | `services/`, `ui/`, `pages/` |
| `domain/` | Python stdlib only | Everything else |

†Services and repositories use try/except imports from `state/` only in factory functions to maintain testability outside Streamlit.

‡**`ui/sync_display.py` and `ui/market_selector.py` exceptions:** These modules import from `state/` and `config` because they are shared presentation components that cannot live in `pages/` (Streamlit auto-discovers `pages/` subdirectories as navigation entries). The layer violation is accepted to avoid Streamlit side effects.

§**`state/sync_state.py` exception:** This module imports `DatabaseConfig` from `config` to query database update timestamps and populate session state. The bidirectional dependency (`state/ → config` here, `config → state/` via deferred import in `DatabaseConfig`) is safe because both sides use deferred or function-scoped imports that prevent circular import at runtime.

**Common Circular Import Causes:**
1. **UI importing from services** - UI layer should only use domain enums/models
2. **Importing from `app.py`** - Entry point should never be imported
3. **State importing from services/repositories** - Since services and repositories import from `state/` in their factory functions, the `state/` module must NOT import from them (would cause circular dependency)

**Example - Correct Pattern:**
```python
# ui/formatters.py - CORRECT
from domain.enums import ShipRole, StockStatus  # ✓ domain only

def get_ship_role_format(role: str) -> str:
    ship_role = ShipRole.from_string(role)
    return f"{ship_role.display_emoji} **{ship_role.display_name}**"
```

**Example - Anti-Pattern (causes circular imports):**
```python
# ui/formatters.py - WRONG
from services.categorization import get_ship_role_object  # ✗ services!
from app import logger  # ✗ entry point!
from state.session_state import ss_get  # ✗ state!
```

## External Resources

- **Current version**: 0.6.8 (see `README.md` for the full changelog)
- **Python version**: 3.12+
- **Package manager**: uv (preferred)
- **Main branch**: main

## Additional Resources & Documentation Index

### Documentation (`docs/` directory)

**User Documentation:**
- `docs_cn.md` - Chinese translation of user guide

**Technical Reference:**
- `architecture_reference.md` - Definitive technical reference for the current architecture
- `change_log.md` - Change log covering the v0.2.0 refactoring (Phases 1-13) through v0.6.x releases
- `module_equivalents.md` - Module equivalents feature architecture, CLI usage, and aggregation pipeline
- `testing.md` - Testing guidelines and pytest patterns

**Guides:**
- `admin_guide.md` - Administrative guide for managing the application
- `walkthrough.md` - Step-by-step walkthroughs

### Project Directories
- **`domain/`**: Core business models (FitItem, FitSummary, StockStatus, ShipRole, PricedItem, MarketConfig, converters)
- **`repositories/`**: Database access layer (BaseRepository, DoctrineRepository, MarketRepository, MarketOrdersRepository, BuildCostRepository, SDERepository)
- **`services/`**: Business logic (DoctrineService, MarketService, BuildCostService, BuilderHelperService, HitListService, JitaPriceService, PricerService, ImportHelperService, LowStockService, SelectionService, ModuleEquivalentsService, TypeResolutionService, TypeNameLocalization, categorization)
- **`state/`**: Session state management (ss_get, ss_has, ss_set, ss_init, get_service, language_state, market_state)
- **`ui/`**: UI formatting utilities, column configurations, reusable popover components, i18n translations, market selector, page chrome
- **`pages/`**: Streamlit application pages
- **`pages/components/`**: Extracted Streamlit rendering components (market_components, dashboard_components, db_refresh, page_chrome)
- **`parser/`**: EFT fitting and item list parser (open source contribution)
- **`tests/`**: pytest unit tests (914 tests)
- **`docs/`**: Documentation
- **`logs/`**: Application logs (git-ignored)
- **`images/`**: UI assets
- **`depreciated-code/`**: Legacy code archive

### External Resources
- **Backend repository**: https://github.com/OrthelT/mkts_backend (ESI API integration, market data updates)
- **Live app**: https://wcmkts.streamlit.app/

## Related Skills

Task-specific guidance lives in `.claude/skills/` and loads on demand:
`wcmkts-setup` (secrets + local dev), `wcmkts-new-page` (adding a Streamlit page),
`wcmkts-troubleshooting` (sync, connection, and data-quality problems).
