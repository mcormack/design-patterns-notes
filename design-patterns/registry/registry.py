
from functools import wraps

# Will contain all registered functions
registry = {}

# Using Decorator:
# Decorator Factory -> accepts arguments
def register_exporter(name):
    def decorator(func):
        registry[name] = func


@register_exporter(data)
def export_pdf(data):
    print(f"Exporting PDF data {data}")


@register_exporter
def export_xlsx(data):
    print(f"Exporting XSLX data {data}")


@register_exporter
def export_json(data):
    print(f"Exporting JSON data {data}")


def export_data(data, format):
    exporter = exporters.get("format")
    if not exporter:
        raise ValueError(f"No {format} exporter found")
    exporter(data)


# # Manual Example:
# registry = {}
# # You need to mannualy register the function:
# registry['my_function'] = my_function

# Usage:

