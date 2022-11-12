"""
JSON serializer for objects not serializable by default json code
Used when exporting to JSON
Last worked on: 09/16/2022
"""

# Imported libraries
from datetime import date, datetime

# Serializer function
def serialize(obj):
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError ("Type %s not serializable" % type(obj))