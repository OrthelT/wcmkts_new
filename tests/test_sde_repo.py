"""
Tests for SDERepository

Tests the SDE repository _impl functions with mocked engines.
Covers type lookups, group/category queries, table exports, and edge cases.
"""
import pytest
import pandas as pd
from unittest.mock import Mock, patch


def _mock_engine():
    """Create a mock engine with context-manager connect()."""
    mock_conn = Mock()
    mock_conn.__enter__ = Mock(return_value=mock_conn)
    mock_conn.__exit__ = Mock(return_value=None)
    mock_engine = Mock()
    mock_engine.connect.return_value = mock_conn
    return mock_engine, mock_conn


class TestGetTypeName:
    def test_returns_name_when_found(self):
        from repositories.sde_repo import _get_type_name_impl
        engine, conn = _mock_engine()
        mock_result = Mock()
        mock_result.fetchone.return_value = ("Tritanium",)
        conn.execute.return_value = mock_result

        result = _get_type_name_impl(engine, 34)
        assert result == "Tritanium"

    def test_returns_none_when_not_found(self):
        from repositories.sde_repo import _get_type_name_impl
        engine, conn = _mock_engine()
        mock_result = Mock()
        mock_result.fetchone.return_value = None
        conn.execute.return_value = mock_result

        result = _get_type_name_impl(engine, 99999999)
        assert result is None

    def test_handles_engine_error(self):
        from repositories.sde_repo import _get_type_name_impl
        engine, conn = _mock_engine()
        conn.execute.side_effect = Exception("DB error")

        with pytest.raises(Exception, match="DB error"):
            _get_type_name_impl(engine, 34)


class TestGetTypeId:
    def test_returns_id_when_found(self):
        from repositories.sde_repo import _get_type_id_impl
        engine, conn = _mock_engine()
        mock_result = Mock()
        mock_result.fetchone.return_value = (34,)
        conn.execute.return_value = mock_result

        result = _get_type_id_impl(engine, "Tritanium")
        assert result == 34

    def test_returns_none_when_not_found(self):
        from repositories.sde_repo import _get_type_id_impl
        engine, conn = _mock_engine()
        mock_result = Mock()
        mock_result.fetchone.return_value = None
        conn.execute.return_value = mock_result

        result = _get_type_id_impl(engine, "NonexistentItem")
        assert result is None


class TestGetGroupsForCategory:
    def test_normal_category_queries_database(self):
        from repositories.sde_repo import _get_groups_for_category_impl
        engine, conn = _mock_engine()
        expected = pd.DataFrame({"groupID": [25], "groupName": ["Frigate"]})

        with patch("pandas.read_sql_query", return_value=expected):
            result = _get_groups_for_category_impl(engine, 6)

        assert len(result) == 1
        assert "groupID" in result.columns

    @patch("pandas.read_csv")
    def test_category_17_reads_from_csv(self, mock_csv):
        from repositories.sde_repo import _get_groups_for_category_impl
        engine, _ = _mock_engine()
        expected = pd.DataFrame({"groupID": [1], "groupName": ["Commodity"]})
        mock_csv.return_value = expected

        result = _get_groups_for_category_impl(engine, 17)

        mock_csv.assert_called_once_with("csvfiles/build_commodity_groups.csv")
        assert len(result) == 1

    def test_category_4_filters_to_group_1136(self):
        from repositories.sde_repo import _get_groups_for_category_impl
        engine, conn = _mock_engine()
        expected = pd.DataFrame({"groupID": [1136], "groupName": ["Ice Product"]})

        with patch("pandas.read_sql_query", return_value=expected) as mock_sql:
            _get_groups_for_category_impl(engine, 4)

        # Verify the query contains the group filter
        call_args = mock_sql.call_args
        query_text = str(call_args[0][0])
        assert "1136" in query_text


class TestGetTypesForCategory:
    def _mock_repo(self, return_value=None, side_effect=None):
        """Create a mock BaseRepository whose read_df returns/raises as given."""
        repo = Mock()
        if side_effect is not None:
            repo.read_df.side_effect = side_effect
        else:
            repo.read_df.return_value = return_value
        return repo

    def test_default_category_filters_by_category_id(self):
        from repositories.sde_repo import _get_types_for_category_impl
        expected = pd.DataFrame({"typeID": [587], "typeName": ["Rifter"]})
        repo = self._mock_repo(return_value=expected)

        result = _get_types_for_category_impl(repo, 6)

        assert list(result.columns) == ["typeID", "typeName"]
        call_args = repo.read_df.call_args
        assert "1136" not in str(call_args[0][0])  # took the else branch, not category 4
        assert call_args.kwargs["params"] == {"category_id": 6}

    def test_category_4_filters_to_group_1136(self):
        from repositories.sde_repo import _get_types_for_category_impl
        expected = pd.DataFrame({"typeID": [4051], "typeName": ["Nitrogen Fuel Block"]})
        repo = self._mock_repo(return_value=expected)

        _get_types_for_category_impl(repo, 4)

        assert "1136" in str(repo.read_df.call_args[0][0])

    @patch("pandas.read_csv")
    def test_category_17_reads_csv_and_binds_groups(self, mock_csv):
        from repositories.sde_repo import _get_types_for_category_impl, _COMMODITY_GROUPS_CSV
        mock_csv.return_value = pd.DataFrame({"groupID": [334, 873]})
        expected = pd.DataFrame({"typeID": [1], "typeName": ["Construction Block"]})
        repo = self._mock_repo(return_value=expected)

        result = _get_types_for_category_impl(repo, 17)

        mock_csv.assert_called_once_with(_COMMODITY_GROUPS_CSV)
        assert repo.read_df.call_args.kwargs["params"] == {"groups": [334, 873]}
        assert len(result) == 1

    @patch("pandas.read_csv", side_effect=FileNotFoundError("missing"))
    def test_category_17_missing_csv_returns_empty(self, _mock_csv):
        from repositories.sde_repo import _get_types_for_category_impl
        repo = self._mock_repo()

        result = _get_types_for_category_impl(repo, 17)

        assert result.empty
        assert list(result.columns) == ["typeID", "typeName", "groupID"]

    def test_returns_empty_when_read_df_raises(self):
        """repo.read_df already exhausted its own recovery ladder (sync +
        backup restore) before raising; this impl just needs to fail soft."""
        from repositories.sde_repo import _get_types_for_category_impl
        repo = self._mock_repo(side_effect=Exception("no such table: sdetypes"))

        result = _get_types_for_category_impl(repo, 6)

        assert result.empty
        assert list(result.columns) == ["typeID", "typeName", "groupID"]


class TestGetTypesForGroup:
    def _mock_repo(self, return_value=None, side_effect=None):
        repo = Mock()
        if side_effect is not None:
            repo.read_df.side_effect = side_effect
        else:
            repo.read_df.return_value = return_value
        return repo

    def test_returns_types_from_local(self):
        from repositories.sde_repo import _get_types_for_group_impl
        expected = pd.DataFrame({"typeID": [34, 35], "typeName": ["Tritanium", "Pyerite"]})
        repo = self._mock_repo(return_value=expected)

        result = _get_types_for_group_impl(repo, 18)

        assert len(result) == 2

    def test_group_332_filters_ram(self):
        from repositories.sde_repo import _get_types_for_group_impl
        data = pd.DataFrame({
            "typeID": [1, 2, 3],
            "typeName": ["R.A.M.- Starship Tech", "R.Db - Foo", "Something Else"],
        })
        repo = self._mock_repo(return_value=data)

        result = _get_types_for_group_impl(repo, 332)

        assert len(result) == 2
        assert "Something Else" not in result["typeName"].values

    def test_returns_empty_when_read_df_raises(self):
        from repositories.sde_repo import _get_types_for_group_impl
        repo = self._mock_repo(side_effect=Exception("no such table: invTypes"))

        result = _get_types_for_group_impl(repo, 18)

        assert result.empty
        assert list(result.columns) == ["typeID", "typeName"]


class TestGetSdeTable:
    @pytest.mark.parametrize("table_name", ["invTypes", "sdetypes"])
    def test_valid_table_returns_data(self, table_name):
        from repositories.sde_repo import _get_sde_table_impl
        engine, conn = _mock_engine()
        expected = pd.DataFrame({"typeID": [34], "typeName": ["Tritanium"]})

        with patch("pandas.read_sql_query", return_value=expected):
            result = _get_sde_table_impl(engine, table_name)

        assert len(result) == 1

    @pytest.mark.parametrize("table_name", ["DROP TABLE invTypes; --", "inv_info"])
    def test_invalid_table_raises_valueerror(self, table_name):
        from repositories.sde_repo import _get_sde_table_impl
        engine, _ = _mock_engine()

        with pytest.raises(ValueError, match="Invalid SDE table name"):
            _get_sde_table_impl(engine, table_name)


class TestGetTech2TypeIds:
    def test_returns_type_id_list(self):
        from repositories.sde_repo import _get_tech2_type_ids_impl
        engine, conn = _mock_engine()
        expected = pd.DataFrame({"typeID": [11176, 11178, 11184]})

        with patch("pandas.read_sql_query", return_value=expected):
            result = _get_tech2_type_ids_impl(engine)

        assert result == [11176, 11178, 11184]


class TestGetBuildableFlags:
    def _sqlite_repo(self, rows):
        """A repo whose read_df() runs the query against an in-memory sdetypes table."""
        from sqlalchemy import create_engine, text

        engine = create_engine("sqlite://")
        with engine.begin() as conn:
            conn.execute(text("CREATE TABLE sdetypes (typeID INTEGER, is_buildable INTEGER)"))
            conn.execute(
                text("INSERT INTO sdetypes VALUES (:type_id, :flag)"),
                [{"type_id": type_id, "flag": flag} for type_id, flag in rows],
            )

        repo = Mock()
        repo.read_df.side_effect = lambda query, params=None: pd.read_sql_query(
            query, engine.connect(), params=params
        )
        return repo

    def test_maps_each_type_id_to_its_flag(self):
        from repositories.sde_repo import _get_buildable_flags_impl

        repo = self._sqlite_repo([(2048, 1), (15681, 0)])

        assert _get_buildable_flags_impl(repo) == {2048: True, 15681: False}

    def test_type_with_no_flag_is_left_out(self):
        """A NULL flag is unknown: the type must not be reported as not buildable."""
        from repositories.sde_repo import _get_buildable_flags_impl

        repo = self._sqlite_repo([(2048, 1), (34, None)])

        assert _get_buildable_flags_impl(repo) == {2048: True}

    def test_failed_read_raises_so_the_cache_does_not_store_it(self):
        from repositories.sde_repo import _get_buildable_flags_impl

        repo = Mock()
        repo.read_df.side_effect = RuntimeError("no such column: is_buildable")

        with pytest.raises(RuntimeError, match="is_buildable"):
            _get_buildable_flags_impl(repo)


class TestModuleLevelGetTypeName:
    @patch("repositories.sde_repo.DatabaseConfig")
    def test_returns_name(self, mock_db_cls):
        from repositories.sde_repo import get_type_name
        engine, conn = _mock_engine()
        mock_db = Mock()
        mock_db.engine = engine
        mock_db_cls.return_value = mock_db

        mock_result = Mock()
        mock_result.fetchone.return_value = ("Tritanium",)
        conn.execute.return_value = mock_result

        assert get_type_name(34) == "Tritanium"

    @patch("repositories.sde_repo.DatabaseConfig")
    def test_returns_none_on_error(self, mock_db_cls):
        from repositories.sde_repo import get_type_name
        mock_db_cls.side_effect = Exception("DB init failed")

        assert get_type_name(34) is None
