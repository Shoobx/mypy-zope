"""Interfaces derived from INativeString and INativeStringLine are recognised
as interfaces
"""
import zope.interface
import zope.schema.interfaces


class IAscii(zope.schema.interfaces.IASCII):
    pass


class IAsciiLine(zope.schema.interfaces.IASCIILine):
    pass


@zope.interface.implementer(IAscii)
class Ascii:
    pass


@zope.interface.implementer(IAsciiLine)
class AsciiLine:
    pass

"""
<output>
schema_native_string.py:17: error: 'Ascii' is missing following 'zope.schema.interfaces.IField' interface members: bind, constraint, default, description, get, missing_value, order, query, readonly, required, set, title, validate.
schema_native_string.py:17: error: 'Ascii' is missing following 'zope.schema.interfaces.IMinMaxLen' interface members: max_length, min_length.
schema_native_string.py:22: error: 'AsciiLine' is missing following 'zope.schema.interfaces.IField' interface members: bind, constraint, default, description, get, missing_value, order, query, readonly, required, set, title, validate.
schema_native_string.py:22: error: 'AsciiLine' is missing following 'zope.schema.interfaces.IMinMaxLen' interface members: max_length, min_length.
</output>
"""
