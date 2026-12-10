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


from odoo import models, fields, api, _
from datetime import date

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
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id',  string='Profesores')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos')


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'profesor'

    name = fields.Char(string='Profesor', required=True)
    dni = fields.Char(string='DNI', required=True)
    coche = fields.Char(string='coche')
    matricula = fields.Char(string='matricula')
    incorporacion = fields.Date(string='Fecha de incorporación')
    antiguedad = fields.Integer(string="Antiguedad", compute='_compute_antiguedad')

    # Función integrada:
    @api.depends('incorporacion')
    def _compute_antiguedad(self):
        for record in self:
            if record.incorporacion:
                record.antiguedad = date.today().year - record.incorporacion.year
            else:
                record.antiguedad = 0
    

    # Relaciones:

    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos')


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'alumno'

    name = fields.Char(string='Alumno', required=True)
    dni = fields.Char(string='DNI', required=True)
    domicilio = fields.Char(string='Domicilio')
    matricula = fields.Char(string='Matricula')
    
    # Relaciones:
    autoescuela_id = fields.Many2one('autoescuela.autoescuela',string='Autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor',string='Profesor')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Examenes')


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'examen'

    name = fields.Char(
    string='Código del Examen',
    default=lambda self: _('Autogenerado'),
    copy=False,
    readonly=True
    )

    fecha = fields.Date(string='Fecha de realización del examen: ')
    precio = fields.Monetary(string='Precio del examen', currency_field='moneda_id')
    clases = fields.Integer('Clases')
    carnet = fields.Char(string='Carnet', required= True, help='AM, A1, A2, A, B')
    aprobado = fields.Boolean(string='Aprobado')

    # Relaciones:

    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', string='Autoescuelas')
    alumno_id = fields.Many2one('autoescuela.alumno',string='Alumno', required= True)
    moneda_id = fields.Many2one('res.currency', string='Moneda')

        # Método para la secuencia:
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('Autogenerado')) == _('Autogenerado'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'autoescuela.examen'
                )

        return super().create(vals_list)




