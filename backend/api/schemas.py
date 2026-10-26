from pydantic import BaseModel, Field
from typing import Optional, List


class TempPressPredictionRequest(BaseModel):
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    pressure: Optional[float] = None
    dew_point: Optional[float] = None
    wind_speed: Optional[float] = None
    wind_direction: Optional[float] = None
    visibility: Optional[float] = None


class WindPredictionRequest(BaseModel):
    temperature: Optional[float] = Field(None, description="Current dry temperature in Celsius")
    dew_point: Optional[float] = Field(None, description="Current dew point in Celsius")
    humidity: Optional[float] = Field(None, description="Current relative humidity percentage")
    wind_dir: Optional[float] = Field(
        None, description="Current wind direction in degrees (0-360)"
    )
    runway_heading: int = Field(
        40, description="Runway heading for BIA (Default: 04 -> 40 degrees)"
    )
    time_utc: Optional[str] = Field(None, description="Time in UTC (HHMM)")
    qnh_hpa: Optional[float] = Field(
        None, description="QNH in hPa - Required for 3H model"
    )


class WindPredictionResponse(BaseModel):
    predicted_wind_speed_kts: float
    wind_dir: float
    headwind_kts: float
    crosswind_kts: float
    runway: str
    status: str
    message: str


class CloudVisibilityRequest(BaseModel):
    temp: Optional[float] = Field(None, description="Dry Temperature in Celsius")
    dew: Optional[float] = Field(None, description="Dew Point in Celsius")
    rh: Optional[float] = Field(None, description="Relative Humidity percentage")
    qnh: Optional[float] = Field(None, description="QNH Pressure in hPa")
    wind: Optional[float] = Field(None, description="Wind Speed in Knots")
    month: float | None = Field(default=6.0, description="Month of the year (1-12)")
    hour: float | None = Field(
        default=12.0, description="Hour of the day in UTC (0-23)"
    )
    wind_dir: float | None = Field(
        default=180.0, description="Wind direction in degrees"
    )
    weather_encoded: float | None = Field(
        default=0.0, description="Encoded weather condition index"
    )


class CloudVisibilityResponse(BaseModel):
    visibility_prediction: int = Field(
        ..., description="Predicted visibility in meters"
    )
    cloud_status: str = Field(..., description="Predicted cloud status/coverage string")


class VerifiedForecastRequest(BaseModel):
    target_time: str
    created_at: Optional[str] = None
    dry_temp_c: float | None = None
    dew_point_c: Optional[float] = None
    wind_speed_kts: float | None = None
    wind_dir: float | None = None
    rh_percent: float | None = None
    clouds: str | None = None
    visibility: float | None = None
    qnh_hpa: Optional[float] = None
    headwind_kts: Optional[float] = None
    crosswind_kts: Optional[float] = None
    remarks: Optional[str] = None


class VerifiedForecastBulkRequest(BaseModel):
    forecasts: List[VerifiedForecastRequest]


class UserCreate(BaseModel):
    username: str
    password: str
    role: str
    name: str
    email: Optional[str] = None
    organisation: Optional[str] = None
    station: Optional[str] = None


class UserLogin(BaseModel):
    username: str
    password: str
    role: str


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    organisation: Optional[str] = None
    station: Optional[str] = None
    phone: Optional[str] = None


class Token(BaseModel):
    access_token: str
    token_type: str


class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    name: str
    email: Optional[str] = None
    organisation: Optional[str] = None
    station: Optional[str] = None

    class Config:
        orm_mode = True
