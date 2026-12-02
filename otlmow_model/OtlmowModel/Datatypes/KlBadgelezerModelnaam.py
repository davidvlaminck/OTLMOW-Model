# coding=utf-8
from types import MappingProxyType

from ..BaseClasses.KeuzelijstField import KeuzelijstField
from ..BaseClasses.KeuzelijstWaarde import KeuzelijstWaarde


# Generated with OTLEnumerationCreator. To modify: extend, do not edit
class KlBadgelezerModelnaam(KeuzelijstField):
    """Lijst van modelnamen voor badgelezers volgens de fabrikant."""
    naam = 'KlBadgelezerModelnaam'
    label = 'Modelnamen badgelezers'
    objectUri = 'https://wegenenverkeer.data.vlaanderen.be/ns/onderdeel#KlBadgelezerModelnaam'
    definition = 'Lijst van modelnamen voor badgelezers volgens de fabrikant.'
    status = 'ingebruik'
    codelist = 'https://wegenenverkeer.data.vlaanderen.be/id/conceptscheme/KlBadgelezerModelnaam'
    options: MappingProxyType[str, KeuzelijstWaarde] = MappingProxyType({
        'architect-blue-card-qr-code': KeuzelijstWaarde(invulwaarde='architect-blue-card-qr-code',
                                                        label='Architect Blue Card & QR Code',
                                                        status='ingebruik',
                                                        definitie='Architect Blue Card & QR Code',
                                                        objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlBadgelezerModelnaam/architect-blue-card-qr-code')
    })

    @classmethod
    def create_dummy_data(cls):
        return cls.create_dummy_data_keuzelijst(cls.options)

