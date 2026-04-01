frappe.ui.form.on('Library Transaction', {
    onload: function(frm) {
        // Auto-fill transaction date with Today if it's a new record
        if (frm.is_new()) {
            frm.set_value('transaction_date', frappe.datetime.get_today());
        }
    },

    book: function(frm) {
        // When a book is selected, check its current status
        if (frm.doc.book && frm.doc.transaction_type === 'Issue') {
            frappe.db.get_value('Book', frm.doc.book, 'status', (r) => {
                if (r && r.status === 'Issued') {
                    frappe.msgprint(__('Warning: This book is already issued to someone else. You will not be able to save this record.'));
                }
            });
        }
    },

    transaction_type: function(frm) {
        // If the user flips the type, re-check availability
        if (frm.doc.transaction_type === 'Issue' && frm.doc.book) {
            this.book(frm);
        }
    }
});
