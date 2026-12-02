# coding=utf-8
from types import MappingProxyType

from ..BaseClasses.KeuzelijstField import KeuzelijstField
from ..BaseClasses.KeuzelijstWaarde import KeuzelijstWaarde


# Generated with OTLEnumerationCreator. To modify: extend, do not edit
class KlBadgelezerMerk(KeuzelijstField):
    """Lijst van merknamen voor badgelezer volgens de fabrikant."""
    naam = 'KlBadgelezerMerk'
    label = 'Merknamen badgelezers'
    objectUri = 'https://wegenenverkeer.data.vlaanderen.be/ns/onderdeel#KlBadgelezerMerk'
    definition = 'Lijst van merknamen voor badgelezer volgens de fabrikant.'
    status = 'ingebruik'
    codelist = 'https://wegenenverkeer.data.vlaanderen.be/id/conceptscheme/KlBadgelezerMerk'
    options: MappingProxyType[str, KeuzelijstWaarde] = MappingProxyType({
        'stid': KeuzelijstWaarde(invulwaarde='stid',
                                 label='STid',
                                 status='ingebruik',
                                 definitie='STid',
                                 objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlBadgelezerMerk/stid')
    })

    @classmethod
    def create_dummy_data(cls):
        return cls.create_dummy_data_keuzelijst(cls.options)

