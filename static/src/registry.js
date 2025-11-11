/* @odoo-module */

import { registry } from "@web/core/registry";
import { PrintLabelPopup } from "./PrintLabelPopup.esm.js";

const popupRegistry = registry.category("popup");
popupRegistry.add("PrintLabelPopup", PrintLabelPopup);
