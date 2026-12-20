# SPDX-License-Identifier: AGPL-3.0-or-later
"""Fork: the `name_workbooks_as_strings` guard for a workbook table whose DocType record has not arrived
yet (it comes with the same release's model sync, after pre-model-sync patches run). The patch must
leave such a table alone; with the record present it goes on to read the column. The site's own
schema is never touched: the patch module's `frappe` is replaced for the call."""

from unittest.mock import MagicMock, patch

from frappe.tests import UnitTestCase
from insights.patches import name_workbooks_as_strings

WORKBOOK = "Insights Workbook"


class TestNameWorkbooksAsStringsGuard(UnitTestCase):
    """The patch leaves a table alone until its DocType record is there."""

    def run_patch(self, record_exists: bool, column_type: str) -> MagicMock:
        fake = MagicMock()
        fake.db.table_exists.return_value = True
        fake.db.exists.return_value = WORKBOOK if record_exists else None
        fake.db.get_column_type.return_value = column_type
        with patch.object(name_workbooks_as_strings, "frappe", fake):
            name_workbooks_as_strings.execute()
        return fake

    def test_a_table_without_its_doctype_record_is_left_alone(self) -> None:
        fake = self.run_patch(record_exists=False, column_type="bigint")
        fake.db.exists.assert_called_once_with("DocType", WORKBOOK)
        fake.db.get_column_type.assert_not_called()
        fake.db.set_value.assert_not_called()

    def test_with_its_record_the_patch_reads_the_column(self) -> None:
        fake = self.run_patch(record_exists=True, column_type="varchar(140)")
        fake.db.get_column_type.assert_called_once_with(WORKBOOK, "name")
        fake.db.set_value.assert_not_called()

    def test_imports_by_dotted_name(self) -> None:
        from insights.patches.name_workbooks_as_strings import execute

        self.assertIs(execute, name_workbooks_as_strings.execute)
