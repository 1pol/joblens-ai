from typing import Self

from pydantic import BaseModel, Field, field_validator, model_validator


class PreferencesIn(BaseModel):
    expected_salary_min: int = Field(ge=0)
    expected_salary_max: int = Field(ge=0)
    experience_years: float = Field(ge=0, le=60, allow_inf_nan=False)
    roles: list[str] = Field(min_length=1, max_length=20)
    locations: list[str] = Field(max_length=20)
    remote_ok: bool = Field(default=True, strict=True)

    # Clean and check roles and locations
    @field_validator("roles", "locations", mode="after")
    @classmethod
    def clean_text_list(cls, values: list[str]) -> list[str]:
        cleaned = [" ".join(value.split()) for value in values]

        if any(not value for value in cleaned):
            raise ValueError("Blank entries are not allowed")

        if len({value.casefold() for value in cleaned}) != len(cleaned):
            raise ValueError("Duplicate entries are not allowed")

        return cleaned

    # Compare the two salaries
    @model_validator(mode="after")
    def check_salary_range(self) -> Self:
        if self.expected_salary_max < self.expected_salary_min:
            raise ValueError(
                "Maximum salary must be greater than or equal to minimum salary"
            )

        return self