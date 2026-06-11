# __manifest__.py
{
    'name': 'Sabzasa_Custom_Translation',
    'version': '1.0',
    'category': 'Localization',
    'summary': 'Overrides specific PO file translations.',
    'depends': ['base', 'hr','crm','mrp','project','mail'], # Replace with the module you are overriding
    'data': [],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
