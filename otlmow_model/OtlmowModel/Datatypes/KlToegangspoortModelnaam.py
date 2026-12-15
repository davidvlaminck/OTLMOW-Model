# coding=utf-8
from types import MappingProxyType

from ..BaseClasses.KeuzelijstField import KeuzelijstField
from ..BaseClasses.KeuzelijstWaarde import KeuzelijstWaarde


# Generated with OTLEnumerationCreator. To modify: extend, do not edit
class KlToegangspoortModelnaam(KeuzelijstField):
    """Lijst met modelnamen voor allerlei types van toegangspoorten volgens de fabrikant"""
    naam = 'KlToegangspoortModelnaam'
    label = 'Toegangspoort modelnaam'
    objectUri = 'https://wegenenverkeer.data.vlaanderen.be/ns/onderdeel#KlToegangspoortModelnaam'
    definition = 'Lijst met modelnamen voor allerlei types van toegangspoorten volgens de fabrikant'
    status = 'ingebruik'
    codelist = 'https://wegenenverkeer.data.vlaanderen.be/id/conceptscheme/KlToegangspoortModelnaam'
    options: MappingProxyType[str, KeuzelijstWaarde] = MappingProxyType({
        'resistor': KeuzelijstWaarde(invulwaarde='resistor',
                                     label='Resistor',
                                     status='ingebruik',
                                     definitie='Resistor',
                                     objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlToegangspoortModelnaam/resistor'),
        'terminus': KeuzelijstWaarde(invulwaarde='terminus',
                                     label='Terminus',
                                     status='ingebruik',
                                     definitie='Terminus',
                                     objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlToegangspoortModelnaam/terminus')
    })

    @classmethod
    def create_dummy_data(cls):
        return cls.create_dummy_data_keuzelijst(cls.options)

