from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"
    _description = "Extensão de Res Config Settings (Account-Analytic)"

    group_analytic_tags = fields.Boolean(
        string="Analytic Tags", implied_group="account_analytic_tag.group_analytic_tags"
    )
