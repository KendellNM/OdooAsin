# -*- coding: utf-8 -*-
import logging
from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

# Passwords placeholder para usuarios demo ISUR.
# CAMBIAR inmediatamente tras primer login via Ajustes > Usuarios.
ISUR_DEMO_PASSWORDS = {
    xml_id: secrets.token_urlsafe(12)  # aleatorio; se restablece desde Ajustes > Usuarios
    for xml_id in (
        'isur_branding.user_isur_finanzas',
        'isur_branding.user_isur_rrhh',
        'isur_branding.user_isur_direccion',
        'isur_branding.user_isur_ingenieros',
        'isur_branding.user_isur_trainees',
    )
}


def post_init_hook(env):
    """Setear passwords para usuarios demo ISUR tras instalar el modulo.

    En Odoo 18 el hook recibe `env` directamente (no (cr, registry) como en
    versiones anteriores).
    """
    for xml_id, password in ISUR_DEMO_PASSWORDS.items():
        try:
            user = env.ref(xml_id, raise_if_not_found=True)
            user.sudo().write({'password': password})
            _logger.info("ISUR: password seteado para usuario %s (login: %s)",
                         user.name, user.login)
        except Exception as e:
            _logger.warning("ISUR: no se pudo setear password para %s: %s", xml_id, e)

    # Forzar company ISUR como principal para usuarios demo
    company = env.ref('isur_branding.company_isur', raise_if_not_found=False)
    if company:
        admin = env.ref('base.user_admin', raise_if_not_found=False)
        if admin:
            admin.sudo().write({
                'company_id': company.id,
                'company_ids': [(6, 0, [company.id, env.ref('base.main_company').id])],
            })
        _logger.info("ISUR: empresa %s creada y configurada", company.name)
