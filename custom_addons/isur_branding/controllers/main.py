# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class IsurBrandController(http.Controller):

    @http.route('/isur/dark_mode/toggle', type='json', auth='user')
    def toggle_dark_mode(self):
        if not request.env.user:
            return {'ok': False}
        request.env.user.sudo().toggle_isur_dark_mode()
        return {'ok': True, 'dark': request.env.user.isur_dark_mode}
