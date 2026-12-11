# -*- coding: utf-8 -*-
from odoo import models, fields, api


class ResUsers(models.Model):
    _inherit = 'res.users'

    isur_dark_mode = fields.Boolean(
        string='ISUR Dark Mode',
        default=False,
        help='Toggle tema oscuro ISUR para este usuario.',
    )
    isur_department_group = fields.Selection(
        selection=[
            ('finanzas', 'Finanzas'),
            ('rrhh', 'RRHH'),
            ('direccion', 'Direccion'),
            ('ingenieros', 'Ingenieros'),
            ('trainees', 'Trainees'),
        ],
        string='Departamento ISUR',
        help='Departamento principal al que pertenece el usuario.',
    )

    @api.model_create_multi
    def create(self, vals_list):
        users = super().create(vals_list)
        for user in users:
            if user.company_id.isur_dark_mode_default:
                user.isur_dark_mode = True
        return users

    def toggle_isur_dark_mode(self):
        self.ensure_one()
        self.isur_dark_mode = not self.isur_dark_mode
        return {
            'type': 'ir.actions.client',
            'tag': 'reload_context',
        }
