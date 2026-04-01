import frappe
from frappe.model.document import Document

class LibraryTransaction(Document):
    def before_submit(self):
        """Handle business logic when a transaction is submitted."""
        if self.transaction_type == "Issue":
            self.validate_book_availability()
            self.update_book_status("Issued")
        elif self.transaction_type == "Return":
            self.update_book_status("Available")

    def validate_book_availability(self):
        """Prevent issuing a book that's already taken."""
        book = frappe.get_doc("Book", self.book)
        if book.status == "Issued":
            frappe.throw(f"Book '{book.title}' is already issued.")

    def update_book_status(self, status):
        """Update the status field on the linked Book document."""
        frappe.db.set_value("Book", self.book, "status", status)
        frappe.msgprint(f"Book status updated to {status}")

    def on_cancel(self):
        """Undo status change if the transaction is cancelled."""
        if self.transaction_type == "Issue":
            self.update_book_status("Available")
        elif self.transaction_type == "Return":
            self.update_book_status("Issued")
