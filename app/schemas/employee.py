from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


def _clean_text(value: str, field: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError(f"{field} must not be blank")
    if not all(ch.isalpha() or ch in " .-'" for ch in value):
        raise ValueError(f"{field} may contain only letters, spaces, '.', '-' and \"'\"")
    return value


class EmployeeBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, examples=["Ravi Kumar"])
    age: int = Field(..., ge=18, le=65, examples=[28])
    salary: float = Field(..., gt=0, le=10_000_000, examples=[55000.0])
    design: str = Field(..., min_length=2, max_length=100, examples=["Software Engineer"])

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        return _clean_text(v, "name")

    @field_validator("design")
    @classmethod
    def validate_design(cls, v: str) -> str:
        return _clean_text(v, "design")


class EmployeeCreate(EmployeeBase):
    eid: int = Field(..., gt=0, examples=[101])


class EmployeeUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    age: Optional[int] = Field(None, ge=18, le=65)
    salary: Optional[float] = Field(None, gt=0, le=10_000_000)
    design: Optional[str] = Field(None, min_length=2, max_length=100)

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: Optional[str]) -> Optional[str]:
        return None if v is None else _clean_text(v, "name")

    @field_validator("design")
    @classmethod
    def validate_design(cls, v: Optional[str]) -> Optional[str]:
        return None if v is None else _clean_text(v, "design")

    @model_validator(mode="after")
    def at_least_one_field(self):
        if not self.model_dump(exclude_none=True):
            raise ValueError("At least one field must be provided for update")
        return self


class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    eid: int
    name: str
    age: int
    salary: float
    design: str


class MessageResponse(BaseModel):
    success: bool = True
    message: str
