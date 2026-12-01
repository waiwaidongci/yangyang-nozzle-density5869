"""Input contract for 喷嘴挤出轮廓密度标定."""
from pydantic import BaseModel, ConfigDict, Field


SLUG = 'yangyang-nozzle-density'
TITLE = '喷嘴挤出轮廓密度标定'
METHOD = '核密度估计 KDE'
TEAM = '东澜模型快速成型室'
WORKFLOW = '把测试丝的线宽和波动转为联合密度，识别低概率的挤出轮廓。'
DOWNSTREAM = '向耗材换线人员提供密度等值阈值与样条回检清单。'
RESOURCE = 'extrusion-strands'
SAMPLE_FILE = 'nozzle-040-PETG.csv'
MIN_ROWS = 35


class Observation(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, allow_inf_nan=False, strict=True)
    id: str = Field(min_length=1, max_length=48, pattern=r"^[A-Za-z0-9._-]+$")
    width_mm: float = Field(ge=0.15, le=1.2)
    width_cv: float = Field(ge=0, le=0.6)


class Parameters(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False, strict=True)
    bandwidth: float = Field(0.36, ge=0.12, le=1.5)


def normalize(rows):
    identifiers = {row["id"] for row in rows}
    if len(identifiers) != len(rows):
        raise ValueError("Observation IDs must be unique within a batch.")
    return rows
