"""
TPTR Document Model
Manual document number version (PAL Engineering Standard)
"""

from odoo import models, fields, api
from datetime import datetime


class TptrDocument(models.Model):

    _name = 'tptr.document'
    _description = 'TPTR Document'
    _rec_name = 'document_no'
    _order = 'create_date desc'

    _inherit = ['mail.thread', 'mail.activity.mixin']


    # =====================================================
    # BASIC INFORMATION
    # =====================================================

    year = fields.Char(
        string="Year",
        default=lambda self: str(datetime.now().year),
        required=True,
        tracking=True
    )


    project_name = fields.Char(
        string="Project Name",
        required=True,
        tracking=True
    )


    project_no = fields.Char(
        string="Project No",
        required=True,
        tracking=True
    )


    drawing_document_name = fields.Text(
        string="Drawing / Document Name",
        tracking=True
    )


    owner = fields.Char(
        string="Owner",
        tracking=True
    )


    class_name = fields.Selection(
        [
            ('LR', 'Lloyd Register'),
            ('Tasneef', 'Tasneef'),
            ('DNV', 'DNV'),
            ('ABS', 'ABS'),
            ('No Class', 'No Class'),
        ],
        string="Class",
        tracking=True
    )


    designer = fields.Char(
        string="Designer",
        default="PT PAL Indonesia",
        tracking=True
    )


    group = fields.Selection(
        [
            ('HO', 'Hull Outfitting'),
            ('MO', 'Machinery Outfitting'),
            ('EO', 'Electrical Outfitting'),
            ('AO', 'Auxiliary Outfitting'),
        ],
        string="Group",
        tracking=True
    )


    scale = fields.Char(
        string="Scale",
        default="No Scale"
    )


    size = fields.Char(
        string="Size",
        default="A4"
    )


    sheet = fields.Char(
        string="Sheet",
        default="1 of 1"
    )


    # =====================================================
    # DOCUMENT CONTROL (MANUAL INPUT)
    # =====================================================

    document_no = fields.Char(
        string="Document No",
        required=True,
        copy=False,
        tracking=True
    )


    revision = fields.Integer(
        string="Revision",
        default=0,
        tracking=True
    )


    # =====================================================
    # IMAGE
    # =====================================================

    project_symbol = fields.Binary(
        string="Project Symbol"
    )


    project_symbol_filename = fields.Char(
        string="Filename"
    )


    # =====================================================
    # WORKFLOW
    # =====================================================

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('review', 'In Review'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
        ],
        string="Status",
        default='draft',
        tracking=True
    )


    # =====================================================
    # WORKFLOW ACTIONS
    # =====================================================

    def action_submit(self):

        self.write({
            'state': 'review'
        })


    def action_approve(self):

        self.write({
            'state': 'approved'
        })


    def action_reject(self):

        self.write({
            'state': 'rejected'
        })


    def action_reset_draft(self):

        self.write({
            'state': 'draft'
        })


    # =====================================================
    # NEW REVISION
    # =====================================================

    def action_new_revision(self):

        self.write({
            'revision': self.revision + 1,
            'state': 'draft'
        })