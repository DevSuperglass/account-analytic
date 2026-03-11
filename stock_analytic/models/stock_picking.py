# Copyright 2023 Quartile Limited
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class StockPicking(models.Model):
    _inherit = "stock.picking"
    _description = "Extensão do modelo stock.picking"

    def button_validate(self):
        self = self.with_context(validate_analytic=True)
        return super().button_validate()
