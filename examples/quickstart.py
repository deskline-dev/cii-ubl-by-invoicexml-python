"""Quickstart: list invoices from a connected CII & UBL by InvoiceXML account.

Run with DESKLINE_API_KEY set and an end user ID:
    python examples/quickstart.py cons_...
"""

import sys

from deskline_cii_ubl_by_invoicexml import DesklineCiiUblByInvoicexmlClient


def main() -> None:
    client = DesklineCiiUblByInvoicexmlClient()
    api = client.for_consumer(sys.argv[1])
    for record in api.iterate_invoices(limit=50):
        print(record["id"])


if __name__ == "__main__":
    main()
