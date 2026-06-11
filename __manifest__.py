# __manifest__.py
{
    'name': 'Custom Translation Override',
    'version': '1.0',
    'category': 'Localization',
    'summary': 'Overrides specific PO file translations.',
    'depends': ['base', 'hr','crm','mrp','project','mail'], # Replace with the module you are overriding
    'data': [],
    'pre_init_hook': 'merge_translations', 
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
