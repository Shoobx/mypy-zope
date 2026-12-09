"""Names bound to the result of invariant, taggedValue or interfacemethod
are dropped by InterfaceClass, so they are not interface members.
"""
import zope.interface
import zope.schema
from zope.interface import interfacemethod
from zope.interface.interface import InterfaceClass


def check_positive(obj):
    pass


class IFoo(zope.interface.Interface):
    value = zope.schema.Int()

    @zope.interface.invariant
    def check_value(obj):
        pass

    @interfacemethod
    def __adapt__(self, obj):
        pass

    tag = zope.interface.taggedValue('key', 'value')
    positive = zope.interface.invariant(check_positive)


class IBar(IFoo):
    def check_value() -> None:
        pass

    @zope.interface.invariant
    def value(obj):
        pass


@zope.interface.implementer(IFoo)
class Foo:
    value = 1


@zope.interface.implementer(IFoo)
class IncompleteFoo:
    pass


@zope.interface.implementer(IBar)
class IncompleteBar:
    pass


class IBaz(zope.interface.Interface):
    x = zope.schema.Int()

    if True:
        tag2 = zope.interface.taggedValue('key', 'value')


class IMeta(metaclass=InterfaceClass):
    y = zope.schema.Int()
    tag3 = zope.interface.taggedValue('key', 'value')


@zope.interface.implementer(IBaz)
class Baz:
    x = 1


@zope.interface.implementer(IMeta)
class Meta:
    y = 1


"""
<output>
interface_non_members.py:44: error: 'IncompleteFoo' is missing following 'IFoo' interface members: value.
interface_non_members.py:49: error: 'IncompleteBar' is missing following '__main__.IFoo' interface members: value.
interface_non_members.py:49: error: 'IncompleteBar' is missing following 'IBar' interface members: check_value.
</output>
"""
