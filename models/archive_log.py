# -*- coding: utf-8 -*-
from odoo import models, fields, api, _

class ConstructionArchiveDocument(models.Model):
    _name = 'construction.archive.document'
    _description = 'Archived Document File'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='كود المستند التلقائي', readonly=True, copy=False)
    file_binary = fields.Binary(string='ملف المستند', required=True)
    file_name = fields.Char(string='اسم الملف الأصلي')
    folder_id = fields.Many2one('construction.folder', string='موقع المجلد الحالي', required=True, ondelete='cascade')
    
    project_code = fields.Char(string='كود المشروع', compute='_compute_project_fields', store=True)
    award_number = fields.Char(string='رقم الإسناد', required=True)
    issuer_type = fields.Char(string='الجهة المُصدرة', required=True)
    zone_building = fields.Char(string='المنطقة / المبنى', required=True)
    level_floor = fields.Char(string='المستوى / الدور', required=True)
    
    doc_type_id = fields.Many2one('construction.document.type', string='نوع المستند', required=True)
    discipline = fields.Selection([
        ('architectural', 'معماري'),
        ('structural', 'إنشائي'),
        ('mechanical', 'ميكانيكا'),
        ('electrical', 'كهرباء')
    ], string='التخصص', required=True)
    
    serial_number = fields.Char(string='الرقم التسلسلي', readonly=True)
    doc_description = fields.Text(string='موضوع المستند (بيتكلم عن ايه)')
    actual_received_date = fields.Date(string='تاريخ الاستلام الفعلي', required=True, default=fields.Date.today)
    sender_receiver_party = fields.Char(string='الجهة المرسل أو المستلم منها', required=True)
    upload_date = fields.Datetime(string='تاريخ الرفع على الأرشيف', default=fields.Datetime.now, readonly=True)
    user_id = fields.Many2one('res.users', string='بواسطة الموظف', default=lambda self: self.env.user, readonly=True)
    is_delayed = fields.Boolean(string='متأخر في الأرشفة', compute='_compute_delay_status', store=True)

    @api.depends('folder_id')
    def _compute_project_fields(self):
        for doc in self:
            if doc.folder_id and doc.folder_id.project_id:
                doc.project_code = doc.folder_id.project_id.code
            else:
                doc.project_code = 'GEN'

    @api.depends('actual_received_date', 'upload_date')
    def _compute_delay_status(self):
        for doc in self:
            if doc.actual_received_date and doc.upload_date:
                delta = doc.upload_date.date() - doc.actual_received_date
                doc.is_delayed = delta.days > 2
            else:
                doc.is_delayed = False

    @api.model
    def create(self, vals):
        folder = self.env['construction.folder'].browse(vals.get('folder_id'))
        project_id = folder.project_id.id if folder else False
        
        last_doc = self.search([('folder_id.project_id', '=', project_id)], order='id desc', limit=1)
        next_serial = (int(last_doc.serial_number) + 1) if last_doc and last_doc.serial_number else 1
        vals['serial_number'] = str(next_serial).zfill(3)

        doc_type_obj = self.env['construction.document.type'].browse(vals.get('doc_type_id'))
        dtype_code = doc_type_obj.code or 'DOC'

        p_code = folder.project_id.code or 'PRJ'
        award = vals.get('award_number', '')
        issuer = vals.get('issuer_type', '')
        zone = vals.get('zone_building', '')
        level = vals.get('level_floor', '')
        disc = vals.get('discipline', '')
        seq = vals['serial_number']

        vals['name'] = f"{p_code}-{award}-{issuer}-{zone}-{level}-{dtype_code}-{disc}-{seq}"
        return super(ConstructionArchiveDocument, self).create(vals)
