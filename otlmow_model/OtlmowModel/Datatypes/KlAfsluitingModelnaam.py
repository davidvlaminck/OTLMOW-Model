# coding=utf-8
from types import MappingProxyType

from ..BaseClasses.KeuzelijstField import KeuzelijstField
from ..BaseClasses.KeuzelijstWaarde import KeuzelijstWaarde


# Generated with OTLEnumerationCreator. To modify: extend, do not edit
class KlAfsluitingModelnaam(KeuzelijstField):
    """De modelnaam van een afsluiting."""
    naam = 'KlAfsluitingModelnaam'
    label = 'Afsluiting modelnaam'
    objectUri = 'https://wegenenverkeer.data.vlaanderen.be/ns/onderdeel#KlAfsluitingModelnaam'
    definition = 'De modelnaam van een afsluiting.'
    status = 'ingebruik'
    codelist = 'https://wegenenverkeer.data.vlaanderen.be/id/conceptscheme/KlAfsluitingModelnaam'
    options: MappingProxyType[str, KeuzelijstWaarde] = MappingProxyType({
        'resistor': KeuzelijstWaarde(invulwaarde='resistor',
                                     label='Resistor',
                                     status='ingebruik',
                                     definitie='Resistor',
                                     objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlAfsluitingModelnaam/resistor')
    })

    @classmethod
    def create_dummy_data(cls):
        return cls.create_dummy_data_keuzelijst(cls.options)

