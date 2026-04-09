from utils.template import unsafe_render_preview

def preview_invoice(payload):
    template = payload.get('template', 'Hello {{name}}')
    return {"rendered": unsafe_render_preview(template, payload)}
