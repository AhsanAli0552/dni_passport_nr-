from odoo import api, fields, models


class DNIPartner(models.Model):
    _inherit = 'res.partner'

    dni_nr = fields.Char(string="DNI/Passport Nr")
