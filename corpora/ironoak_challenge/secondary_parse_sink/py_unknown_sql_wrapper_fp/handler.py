from flask import request
import acme_wire

def fetch_invoice():
    inv_id = request.args.get("invoice_id", "")
    return acme_wire.dispatch_frame("SELECT amount, currency FROM invoices WHERE invoice_id = ?", [inv_id])
