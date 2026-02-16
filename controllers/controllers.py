# -*- coding: utf-8 -*-
# from odoo import http


# class TptrPal(http.Controller):
#     @http.route('/tptr_pal/tptr_pal', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tptr_pal/tptr_pal/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tptr_pal.listing', {
#             'root': '/tptr_pal/tptr_pal',
#             'objects': http.request.env['tptr_pal.tptr_pal'].search([]),
#         })

#     @http.route('/tptr_pal/tptr_pal/objects/<model("tptr_pal.tptr_pal"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tptr_pal.object', {
#             'object': obj
#         })

