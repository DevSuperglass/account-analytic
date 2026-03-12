# Copyright 2024 APSL - Nagarro
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class AccountAnalyticLine(models.Model):
    _inherit = "account.analytic.line"
    _description = "Extensão de Account Analytic Line (Account-Analytic)"

    analytic_org = fields.Char(
        string="Analytic Organization",
        related="partner_id.analytic_org_id.name",
        store=True,
    )
