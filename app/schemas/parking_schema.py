from app.extensions import ma
from app.models.parking import Parking
from marshmallow import fields


class ParkingSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Parking

    id = ma.auto_field(dump_only=True)

    nome = fields.String(required=True)

    endereco = fields.String(required=True)