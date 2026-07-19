# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    nossa_referencia = fields.Char(
        string="Nossa Referência",
        copy=False,
        help="Referência interna da Encomenda (ECF), de preenchimento manual.",
    )
