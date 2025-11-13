# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class cyb_dni_nr(models.Model):
#     _name = 'cyb_dni_nr.cyb_dni_nr'
#     _description = 'cyb_dni_nr.cyb_dni_nr'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

