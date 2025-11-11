# Copyright 2023 Camptocamp SA (https://www.camptocamp.com).
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "POS Product Label",
    "summary": "Print product labels from the POS",
    "version": "17.0.1.0.0",
    "author": "Yousif Shakir",
    "maintainers": ["yousifshakir"],
    "website": "https://github.com/OCA/pos",
    "license": "AGPL-3",
    "category": "Point of Sale",
    "depends": ["point_of_sale"],
    "data": [],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_product_label/static/src/**/*.js",
            "pos_product_label/static/src/**/*.xml",
            "pos_product_label/static/src/**/*.scss",
        ],
    },
}
