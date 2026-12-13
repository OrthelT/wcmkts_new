# Hit List UI handoff

[PR #97](https://github.com/OrthelT/wcmkts_new/pull/97) adds an exact item picker
and bold target shortfalls. The [demo screenshot](hit-list.png) shows that baseline.
The following proposals are for review. Start with the first two if the priority is
helping a shopper decide what to buy.

## 1. Show complete fits available on the market alongside target fits

The current **Fits in stock** column in **Fit breakdown** counts how many fits one
item can supply. A shopper can easily read it as the number of complete fits available.

Add a **Fits available / target** column to the main table for a single fit. For
items shared across fits, show each fit's count next to its name in the breakdown.
Avoid adding counts across fits because they can draw on the same stock.
Rename the existing item count to **Fits this item supplies**.

For example, suppose the target is 30 Drakes. The market has 20 hulls and 36
extenders, and each fit needs three extenders. With ample stock of everything else,
the market can supply **12 / 30** complete fits. Selecting only the hull should
still show **12 / 30**, even though the hull row alone supports 20.

- Calculate availability across all required items for each fit before item,
  category, source, search or shortage filters. Use the active hub's equivalent
  module rules. Compare with `FitDataBuilder.aggregate_summaries()` in
  `services/doctrine_service.py` and use `ship_target` for the denominator.
- Verify that filtering out the limiting item leaves the count unchanged, that
  missing stock data never becomes a false zero, and that two fits sharing an
  item retain separate counts. Show counts above target without capping them.

## 2. Preview the quantity that will be copied

**Need for target** is prominent, while the shopping list defaults to **Larger of
both**. In the demo, Nanite Repair Paste meets its target and still adds 1,000
units to Multibuy for 14 days of cover.

Move the existing quantity selector above the table and show a sortable **Buy**
column beside **Need for target**. Derive it from the same basis as Multibuy and
CSV. Keep the table rows stable when the basis changes. Leave zero quantities
blank and omit them from both exports.

Check the paste example under **To target** and **Larger of both**. The line should
disappear and return in both exports. When sales are unavailable, use target only.

## 3. Make the filter counts easier to interpret

The metric cards count items before **Show** is applied. A table with two rows
can therefore sit below a **Doctrine items** count of three. Change the caption
to read “Showing 2 of 3 matching items below target” or “2 below target · 3 items
in scope.” Include the selected row count when it changes the shopping list.

Check that changing **Show** updates the caption while the cards keep their
original totals. Clearing the selection should restore the whole visible list.

## 4. Help users recover from an empty result

Exact item picks and **Search items** both narrow the list. Selecting Drake and
searching for “paste” yields no rows. Put a **Clear item filters** action beside
the empty message that clears item picks, search, categories, source and **Show**
to **All items**. Keep the current market, doctrine, fit and days of cover.

Verify that clearing restores the scoped items and removes stale row selections.

## 5 Add filter by priority urgency (user request)
The table displays three colored dots corresponding to how urgently it is needed: 
- 🔴 critical
- 🟠 needs attention 
- 🟢 healthy 
Add a filter that allows a user to select only items at that urgency level 

## Implementation notes

Keep calculations in `services/hit_list_service.py`, controls and export scope in
`pages/hit_list.py`, table definitions in `ui/column_definitions.py` and labels
in `ui/i18n.py`. Extend `tests/test_hit_list_service.py` with the examples above.
Check narrow screens with the sidebar open before adding columns to the main table.
