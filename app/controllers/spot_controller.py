from app.extensions import db
from app.models.parking_spot import ParkingSpot
from app.models.parking import Parking
from app.schemas.parking_spot_schema import ParkingSpotSchema
from app.utils.response import success_response

spot_schema = ParkingSpotSchema()

spots_schema = ParkingSpotSchema(
    many=True
)


def listar_vagas():

    vagas = ParkingSpot.query.all()

    return success_response(
        spots_schema.dump(vagas)
    )


def criar_vaga(data):

    dados_validados = spot_schema.load(data)


    Parking.query.get_or_404(
        dados_validados["parking_id"]
    )


    nova_vaga = ParkingSpot(
        **dados_validados
    )


    db.session.add(
        nova_vaga
    )

    db.session.commit()


    return success_response(
        spot_schema.dump(nova_vaga),
        201
    )



def atualizar_status_vaga(id, data):

    vaga = ParkingSpot.query.get_or_404(id)


    dados_validados = spot_schema.load(
        data,
        partial=True
    )


    if "ocupada" in dados_validados:
        vaga.ocupada = dados_validados["ocupada"]


    db.session.commit()


    return success_response(
        spot_schema.dump(vaga)
    )



def listar_vagas_por_estacionamento(parking_id):

    Parking.query.get_or_404(
        parking_id
    )


    vagas = ParkingSpot.query.filter_by(
        parking_id=parking_id
    ).all()


    return success_response(
        spots_schema.dump(vagas)
    )