# coding=utf-8
from types import MappingProxyType

from ..BaseClasses.KeuzelijstField import KeuzelijstField
from ..BaseClasses.KeuzelijstWaarde import KeuzelijstWaarde


# Generated with OTLEnumerationCreator. To modify: extend, do not edit
class KlAfsluitingMerk(KeuzelijstField):
    """Het merk van een afsluiting."""
    naam = 'KlAfsluitingMerk'
    label = 'Afsluiting merk'
    objectUri = 'https://wegenenverkeer.data.vlaanderen.be/ns/onderdeel#KlAfsluitingMerk'
    definition = 'Het merk van een afsluiting.'
    status = 'ingebruik'
    codelist = 'https://wegenenverkeer.data.vlaanderen.be/id/conceptscheme/KlAfsluitingMerk'
    options: MappingProxyType[str, KeuzelijstWaarde] = MappingProxyType({
        'kopal': KeuzelijstWaarde(invulwaarde='kopal',
                                  label='Kopal',
                                  status='ingebruik',
                                  definitie='Kopal',
                                  objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlAfsluitingMerk/kopal')
    })

    @classmethod
    def create_dummy_data(cls):
        return cls.create_dummy_data_keuzelijst(cls.options)

