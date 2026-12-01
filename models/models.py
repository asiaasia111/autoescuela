# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class autoescuela(models.Model):
#     _name = 'autoescuela.autoescuela'
#     _description = 'autoescuela.autoescuela'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100


from odoo import models, fields, api

# Creamos las clases:

class autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'autoescuela'

    name = fields.Char(string='Nombre', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Contacto')

    # Relaciones:

    examen_ids = fields.Many2many('autoescuela.examen', string='Examenes')
    profesor_ids = fields.One2many('autoescuela.profesor', string='Profesores')
    alumno_ids = fields.One2many('autoescuela.alumno', string='Alumnos')


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'profesor'

    name = fields.Char(string='Profesor', required=True)
    dni = fields.CHar(string='DNI.')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Contacto')

    # Relaciones:

    examen_ids = fields.Many2many('autoescuela.examen', string='Examenes')
    profesor_ids = fields.One2many('autoescuela.profesor', string='Profesores')
    alumno_ids = fields.One2many('autoescuela.alumno', string='Alumnos')







class examen(models.Model):
    _name = 'autoescuela.examen'
   _description = 'examen'

    name = fields.Char(string='Examen', required = True)
    fecha = fields.Date(string='Fecha de realización del examen: ')
    precio = fields.Monetary(string='Precio')
    clases = fields.Integer('Clases', compute= '_get_clases')
    carnet = fields.Char(string='Carnet', required = True)
    aprobado = fields.Boolean(string='Aprobado')




