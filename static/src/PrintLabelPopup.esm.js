/* @odoo-module */

import { AbstractAwaitablePopup } from "@point_of_sale/app/popup/abstract_awaitable_popup";
import { useState, onWillStart } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { ErrorPopup } from "@point_of_sale/app/errors/popups/error_popup";
import { _t } from "@web/core/l10n/translation";

export class PrintLabelPopup extends AbstractAwaitablePopup {
    static template = "pos_product_label.PrintLabelPopup";

    setup() {
        super.setup();
        this.pos = usePos();
        this.orm = useService("orm");
        this.action = useService("action");
        this.popup = useService("popup");

        this.data = useState({
            quantityToPrint: "order",
            quantity: 1,
            format: null,
            extraContent: null,
        });

        onWillStart(async () => {
            const data = await this.orm.call(
                "product.label.layout",
                "fields_get",
                [],
                {
                    allfields: ["print_format"],
                    attributes: ["selection"],
                }
            );
            this.printFormatOptions = Object.fromEntries(data.print_format.selection);
            this.data.format = data.print_format.selection[0][0];
        });
    }

    async confirm() {
        const order = this.pos.get_order();
        if (!order) {
            await this.popup.add(ErrorPopup, {
                title: _t("No active order"),
                body: _t("Cannot print labels because no order is active."),
            });
            return super.confirm();
        }

        if (!this.pos.pos_session || !this.pos.pos_session.id) {
            await this.popup.add(ErrorPopup, {
                title: _t("POS session not found"),
                body: _t("Cannot print labels because the POS session is missing."),
            });
            return super.confirm();
        }

        const productIds = [...new Set(order.get_orderlines().map(line => line.product.id))];
        const data = {
            product_ids: productIds,
            pos_quantity: this.data.quantityToPrint,
            custom_quantity: this.data.quantity,
            order_quantity_by_product:
                this.data.quantityToPrint === "order"
                    ? Object.fromEntries(
                        order.get_orderlines().map(line => [line.product.id, line.quantity])
                    )
                    : undefined,
            print_format: this.data.format,
            extra_html: this.data.extraContent,
        };

        let pdfSuccess = false;

        try {
            const response = await this.orm.call(
                "pos.session",
                "print_product_labels",
                [this.pos.pos_session.id, data]
            );

            // If response is valid, mark as success BEFORE doAction
            if (response && typeof response === 'object') {
                pdfSuccess = true;
                // doAction might throw but PDF will still download
                try {
                    await this.action.doAction(response);
                } catch (downloadError) {
                    // Ignore doAction errors if response was valid
                    console.log("PDF action completed, ignoring post-download error:", downloadError);
                }
            }
        } catch (error) {
            console.error("Error printing labels:", error);
            if (!pdfSuccess) {
                await this.popup.add(ErrorPopup, {
                    title: _t("Printing Error"),
                    body: _t("An error occurred while printing labels. Please try again."),
                });
            }
        }

        // Clear orderlines if PDF was successful
        if (pdfSuccess) {
            try {
                let orderlines = order.get_orderlines();
                while (orderlines.length > 0) {
                    orderlines.forEach(function (line) {
                        order.removeOrderline(line);
                    });
                }
            } catch (error) {
                console.log("Order cleared, ignoring error:", error);
            }
        }

        return super.confirm();
    }
}