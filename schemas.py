from typing import List, Optional, Literal

from pydantic import BaseModel, Field


class Representative(BaseModel):
    name: str = Field(description="Name of the representative.")
    role: str = Field(description="Role or title of the representative.")


class Party(BaseModel):
    name: str = Field(description="Full legal name of the entity.")
    cnpj: str = Field(description="CNPJ formatted as XX.XXX.XXX/XXXX-XX.")
    address: Optional[str] = Field(default=None, description="Full address.")
    cep: Optional[str] = Field(default=None, description="CEP formatted as XXXXX-XXX.")
    representative: Optional[Representative] = Field(
        default=None,
        description="Details of the representative."
    )


class BiddingProcess(BaseModel):
    type: str = Field(description="Type of bidding process, e.g., 'Pregão'.")
    number: str = Field(description="Identification number of the bidding process.")


class ContractItem(BaseModel):
    item_number: Optional[float] = Field(
        default=None,
        description="Sequential number of the item."
    )
    specification: str = Field(description="Detailed description of the item/service.")
    catser_code: Optional[str] = Field(default=None, description="CATSER code.")
    estimated_annual_quantity: Optional[float] = Field(
        default=None,
        description="Estimated annual quantity."
    )
    monthly_unit_value: Optional[float] = Field(
        default=None,
        description="Monthly unit value."
    )
    annual_total_value: Optional[float] = Field(
        default=None,
        description="Total annual value."
    )


class ValidityPeriod(BaseModel):
    duration_months: float = Field(description="Duration in months.")
    start_date: str = Field(description="Start date YYYY-MM-DD.")
    end_date: str = Field(description="End date YYYY-MM-DD.")
    prorogation_limit_months: Optional[float] = Field(
        default=None,
        description="Max prorogation in months."
    )


class BudgetAllocation(BaseModel):
    management_unit: str = Field(description="Management unit code.")
    source: str = Field(description="Budget source code.")
    work_program: str = Field(description="Work program code.")
    expense_element: str = Field(description="Expense element code.")
    pi: str = Field(description="Plano Interno code.")


class Signatory(BaseModel):
    name: str = Field(description="Name of the signatory.")
    role: str = Field(description="Role/title.")
    party_type: Literal["CONTRATANTE", "CONTRATADA"] = Field(
        description="Represents contracting or contracted party."
    )


class OtherParty(BaseModel):
    name: str = Field(description="Name of the individual.")
    role: str = Field(description="Role/title.")


class Resume(BaseModel):
    contract_number: str = Field(description="Unique contract identifier.")
    contract_type: Optional[str] = Field(
        default=None,
        description="Type of contract."
    )
    process_number: str = Field(description="Administrative process number.")
    bidding_process: Optional[BiddingProcess] = Field(
        default=None,
        description="Bidding process details."
    )
    contracting_party: Party = Field(description="Contracting entity.")
    contracted_party: Party = Field(description="Contracted entity.")
    object_description: str = Field(description="Contract object description.")
    contract_items: Optional[List[ContractItem]] = Field(
        default=None,
        description="List of contract items."
    )
    total_contract_value: float = Field(description="Total contract value.")
    validity_period: ValidityPeriod = Field(description="Validity details.")
    guarantee_required: bool = Field(description="Whether guarantee is required.")
    budget_allocation: Optional[BudgetAllocation] = Field(
        default=None,
        description="Budget allocation details."
    )
    contract_signing_date: str = Field(description="Signing date YYYY-MM-DD.")
    signatories: List[Signatory] = Field(description="Contract signatories.")
    other_involved_parties: Optional[List[OtherParty]] = Field(
        default=None,
        description="Other involved individuals."
    )
