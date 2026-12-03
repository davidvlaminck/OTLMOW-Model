# coding=utf-8
from types import MappingProxyType

from ..BaseClasses.KeuzelijstField import KeuzelijstField
from ..BaseClasses.KeuzelijstWaarde import KeuzelijstWaarde


# Generated with OTLEnumerationCreator. To modify: extend, do not edit
class KlLuidsprekerMerk(KeuzelijstField):
    """Het merk van de luidspreker."""
    naam = 'KlLuidsprekerMerk'
    label = 'Luidspreker merk'
    objectUri = 'https://wegenenverkeer.data.vlaanderen.be/ns/onderdeel#KlLuidsprekerMerk'
    definition = 'Het merk van de luidspreker.'
    status = 'ingebruik'
    codelist = 'https://wegenenverkeer.data.vlaanderen.be/id/conceptscheme/KlLuidsprekerMerk'
    options: MappingProxyType[str, KeuzelijstWaarde] = MappingProxyType({
        'csag': KeuzelijstWaarde(invulwaarde='csag',
                                 label='CSAG',
                                 status='ingebruik',
                                 definitie='CSAG',
                                 objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlLuidsprekerMerk/csag'),
        'harman': KeuzelijstWaarde(invulwaarde='harman',
                                   label='Harman',
                                   status='ingebruik',
                                   definitie='Harman',
                                   objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlLuidsprekerMerk/harman'),
        'ic-audio': KeuzelijstWaarde(invulwaarde='ic-audio',
                                     label='IC Audio',
                                     status='ingebruik',
                                     definitie='IC Audio',
                                     objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlLuidsprekerMerk/ic-audio'),
        'inim': KeuzelijstWaarde(invulwaarde='inim',
                                 label='Inim',
                                 status='ingebruik',
                                 definitie='inim',
                                 objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlLuidsprekerMerk/inim'),
        'smartsd': KeuzelijstWaarde(invulwaarde='smartsd',
                                    label='SmartSD',
                                    status='verwijderd',
                                    definitie='SmartSD',
                                    objectUri='https://wegenenverkeer.data.vlaanderen.be/id/concept/KlLuidsprekerMerk/smartsd')
    })

    @classmethod
    def create_dummy_data(cls):
        return cls.create_dummy_data_keuzelijst(cls.options)

