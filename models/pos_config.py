# Copyright 2023 Camptocamp SA (https://www.camptocamp.com).
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class PosConfig(models.Model):
    _inherit = "pos.config"
    # Button is always enabled in POS - no configuration needed
