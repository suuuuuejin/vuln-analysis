def unsafe_render_preview(template, context):
    rendered = template
    for key, value in context.items():
        rendered = rendered.replace('{{' + key + '}}', str(value))
    return rendered
