# ISUR Odoo 18 Stack

Branding corporativo ISUR (Perú) + roles por departamento + dark mode.
Stack Docker: backend (Odoo 18) + frontend (nginx) + base de datos (PostgreSQL 18).

## Acceso

| Servicio | URL | Credenciales |
|---|---|---|
| Frontend (nginx) | http://localhost | usuario admin (definido al crear la BD) |
| Backend directo | http://localhost:8069 | usuario admin |
| DB PostgreSQL | localhost:5432 | ver `.env` (no incluido en el repo) |

## Usuarios ISUR por departamento

| Departamento | Login | Password | Grupo |
|---|---|---|---|
| Finanzas | finanzas@isur.pe | (aleatoria, restablecer en Ajustes > Usuarios) | group_isur_finanzas |
| RRHH | rrhh@isur.pe | (aleatoria, restablecer en Ajustes > Usuarios) | group_isur_rrhh |
| Dirección | direccion@isur.pe | (aleatoria, restablecer en Ajustes > Usuarios) | group_isur_direccion |
| Ingeniería | ingenieria@isur.pe | (aleatoria, restablecer en Ajustes > Usuarios) | group_isur_ingenieros |
| Trainees | trainee@isur.pe | (aleatoria, restablecer en Ajustes > Usuarios) | group_isur_trainees |

> Cambiar passwords inmediatamente tras primer login: Ajustes > Usuarios.

## Empresa ISUR

- **Nombre:** ISUR S.A.C.
- **RUC:** 20512345671 (placeholder)
- **País:** Perú (Lima)
- **Moneda:** PEN
- **Dirección:** Av. Javier Prado Este 1234, Lima 15046

## Stack Docker

```
isur_db        PostgreSQL 18 Alpine    (puerto 5432)
isur_backend   Odoo 18.0 Community     (puerto 8069, 8072 longpolling)
isur_frontend  Nginx Alpine            (puerto 80, proxy a backend)
```

### Comandos

```powershell
# Levantar stack
docker compose up -d

# Ver logs
docker logs -f isur_backend

# Parar / reiniciar
docker compose stop
docker compose restart backend

# Reconstruir tras cambiar módulo
docker compose restart backend

# Actualizar módulo sin reiniciar todo
docker compose exec backend odoo -c /etc/odoo/odoo.conf -d isur_db -u isur_branding --stop-after-init

# Shell Odoo
docker compose exec backend odoo shell -c /etc/odoo/odoo.conf -d isur_db

# Backup DB
docker exec isur_db pg_dump -U odoo isur_db > backup_$(date +%Y%m%d).sql
```

## Estructura módulo isur_branding

```
custom_addons/isur_branding/
├── __manifest__.py              # manifiesto + assets SCSS/JS
├── __init__.py
├── hooks.py                     # post_init_hook: passwords demo + config empresa
├── models/
│   ├── res_company_isur.py      # campos: isur_primary_color, isur_accent_color, isur_dark_mode_default
│   └── res_users_isur.py        # campos: isur_dark_mode, isur_department_group + toggle_isur_dark_mode()
├── controllers/main.py          # endpoint /isur/dark_mode/toggle (JSON)
├── security/
│   ├── isur_groups.xml          # 5 grupos: finanzas, rrhh, direccion, ingenieros, trainees
│   ├── isur_security.xml        # record rules por empresa/departamento
│   └── ir.model.access.csv
├── data/
│   ├── isur_company_data.xml    # empresa ISUR S.A.C. Perú
│   ├── isur_users_data.xml      # 5 usuarios demo
│   └── isur_dark_mode_data.xml
├── views/
│   ├── isur_company_views.xml   # form empresa + campos branding
│   ├── isur_user_views.xml      # preferencias usuario + dark mode + departamento
│   ├── isur_assets.xml          # logo login ISUR + body class dark mode
│   ├── isur_frontend_assets.xml # footer portal ISUR
│   ├── isur_menus.xml           # menú raíz ISUR + submenús por departamento
│   └── isur_dashboards.xml      # dashboards por área
└── static/
    ├── src/scss/
    │   ├── isur_primary.scss    # variables: #E63946 rojo, #F4A261 ámbar, #1D3557 dark
    │   ├── isur_backend.scss    # estilos backend
    │   ├── isur_frontend.scss   # login + portal
    │   └── isur_dark.scss       # tema oscuro
    ├── src/js/isur_dark_mode.js # toggle dark mode + persistencia localStorage
    └── src/img/isur_logo.svg    # wordmark ISUR (rojo + amarillo)
```

## Paleta ISUR

| Token | Hex | Uso |
|---|---|---|
| Primary | `#E63946` | Rojo corporativo (botones, navbar, links) |
| Accent | `#F4A261` | Ámbar/dorado (hover, badges) |
| Dark | `#1D3557` | Header, textos, footer |
| Light | `#F1FAEE` | Fondos claros |
| Yellow | `#FFD166` | Detalles, subline |

Editar colores por empresa: Ajustes > Empresas > ISUR S.A.C. > ISUR Branding.

## Dark mode

Toggle desde preferencias de usuario (Ajustes > Usuarios > ISUR > Dark Mode)
o vía endpoint `/isur/dark_mode/toggle`. Persiste en DB + localStorage.

## Notas / pendientes

- **hr_payroll**: no incluido en Community (es Enterprise). Instalado `hr_contract` + `hr_holidays` + `hr_attendance` como planilla básica. Para nómina completa: instalar módulo OCA `hr_payroll` (requiere git clone del repo OCA/hr-hr_payroll).
- **Datos fiscales ISUR**: RUC, dirección y teléfono son placeholders. Actualizar vía Ajustes > Empresas.
- **Logo**: wordmark SVG generado. Reemplazar `static/src/img/isur_logo.svg` con logo real cuando esté disponible.
- **HTTPS**: para producción, añadir certbot/Let's Encrypt en nginx o usar Traefik.

## Reglas de seguridad por grupo

- **Finanzas**: ve asientos contables de su empresa (account.move filtrado por company_id)
- **RRHH**: ve empleados de su empresa (hr.employee filtrado por company_id)
- **Ingenieros**: ve proyectos de su empresa (project.project filtrado por company_id)
- **Trainees**: ve solo sus propios timesheets (account.analytic.line filtrado por user_id)
- **Dirección**: acceso system + consolidado (hereda base.group_system)
