# -*- coding: utf-8 -*-
from odoo import models, fields, api, _

class ConstructionProject(models.Model):
    _name = 'construction.project.archive'
    _description = 'Construction Project Directory'
    _order = 'name asc'

    name = fields.Char(string='اسم المشروع', required=True)
    code = fields.Char(string='كود المشروع', required=True)
    folder_ids = fields.One2many('construction.folder', 'project_id', string='مجلدات الأقسام')

    @api.model
    def create(self, vals):
        project = super(ConstructionProject, self).create(vals)
        departments = [
            _('Technical Office (المكتب الفني)'),
            _('Site Execution (إدارة التنفيذ)')
        ]
        for dept in departments:
            self.env['construction.folder'].create({
                'name': dept,
                'project_id': project.id,
                'folder_type': 'project'
            })
        return project

class ConstructionDocumentType(models.Model):
    _name = 'construction.document.type'
    _description = 'Document Specific Type'
    _order = 'name'

    name = fields.Char(string='نوع المستند', required=True)
    code = fields.Char(string='كود الاختصار التلقائي', required=True)

class ConstructionFolder(models.Model):
    _name = 'construction.folder'
    _description = 'Archive Folder'
    _parent_name = "parent_id"
    _parent_store = True

    name = fields.Char(string='اسم المجلد', required=True)
    folder_type = fields.Selection([
        ('project', 'مجلد مشروع'),
        ('company', 'مجلد مستندات الشركة')
    ], string='نوع المجلد', required=True, default='project')
    
    project_id = fields.Many2one('construction.project.archive', string='المشروع التابع له', ondelete='cascade')
    parent_id = fields.Many2one('construction.folder', string='المجلد الأب', ondelete='cascade')
    child_ids = fields.One2many('construction.folder', 'parent_id', string='المجلدات الفرعية')
    parent_path = fields.Char(index=True)
    document_ids = fields.One2many('construction.archive.document', 'folder_id', string='المستندات')
