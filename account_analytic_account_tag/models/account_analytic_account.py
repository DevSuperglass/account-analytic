# Copyright 2023 ACSONE SA/NV
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class AccountAnalyticAccount(models.Model):
    _inherit = ["account.analytic.account"]
    _description = "Extensão de Account Analytic Account (Account-Analytic)"

    tag_ids = fields.Many2many(
        "account.analytic.tag",
        "account_analytic_account_tag_rel",
        "account_id",
        "tag_id",
        string="Tags",
        copy=True,
    )
