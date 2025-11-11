/** @odoo-module **/
import { Component } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";
import { PrintLabelPopup } from "./PrintLabelPopup.esm";

export class PrintLabelButton extends Component {
    static template = "pos_product_label.PrintLabelButton";

    setup() {
        this.pos = usePos();
        this.popup = useService("popup");
    }

    async onClick() {
        await this.popup.add(PrintLabelPopup);
    }
}

// Add button to ProductScreen control buttons
ProductScreen.addControlButton({
    component: PrintLabelButton,
    condition: () => true,  // always show
});