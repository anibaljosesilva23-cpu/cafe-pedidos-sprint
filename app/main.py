from datetime import date
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.calculadora import calcular_resumen_pedido

app = FastAPI(title="API Café La Montaña")


class ItemPedido(BaseModel):
    producto: str
    cantidad: int = Field(gt=0)


class SolicitudPedido(BaseModel):
    items: list[ItemPedido]
    fecha: date | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "UP"}


@app.post("/api/pedidos/total")
def calcular_total_pedido(solicitud: SolicitudPedido) -> dict[str, int]:
    try:
        items_dict = [{"producto": i.producto, "cantidad": i.cantidad} for i in solicitud.items]
        return calcular_resumen_pedido(items=items_dict, hoy=solicitud.fecha)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc