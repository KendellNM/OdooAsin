# -*- coding: utf-8 -*-
from odoo import models, fields, api


class ResCompany(models.Model):
    _inherit = 'res.company'

    isur_dark_mode_default = fields.Boolean(
        string='ISUR Dark Mode por defecto',
        default=False,
        help='Activa tema oscuro ISUR para nuevos usuarios de esta empresa.',
    )
    isur_primary_color = fields.Char(
        string='Color primario ISUR',
        default='#E63946',
        help='Rojo corporativo ISUR.',
    )
    isur_accent_color = fields.Char(
        string='Color acento ISUR',
        default='#F4A261',
        help='Ambar/dorado corporativo ISUR.',
    )
