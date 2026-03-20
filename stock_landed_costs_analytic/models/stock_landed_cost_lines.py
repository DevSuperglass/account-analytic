# Copyright 2020 ACSONE SA/NV
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class StockLandedCostLines(models.Model):

    _name = "stock.landed.cost.lines"
    _description = "Gerenciamento de Stock Landed Cost Lines (Account-Analytic)"
    _inherit = ["stock.landed.cost.lines", "analytic.mixin"]
