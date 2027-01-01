class CharityEcosystemError(ValueError):
    """Base domain exception for the Charity Ecosystem module."""


class RegistrationRequestNotFound(CharityEcosystemError):
    pass


class RegistrationRequestNotPending(CharityEcosystemError):
    pass


class RegistrationAlreadyPending(CharityEcosystemError):
    pass


class OrganizationAlreadyAssigned(CharityEcosystemError):
    pass


class CorrectionRequestNotFound(CharityEcosystemError):
    pass


class CorrectionRequestAlreadyPending(CharityEcosystemError):
    pass


class CorrectionRequestNotPending(CharityEcosystemError):
    pass


class StaleOrganizationCorrection(CharityEcosystemError):
    pass


class RepresentativeChangeNotAllowed(CharityEcosystemError):
    pass


class RepresentativeAlreadyAssigned(CharityEcosystemError):
    pass


class OrganizationNotActive(CharityEcosystemError):
    pass


class OrganizationCannotBeArchived(CharityEcosystemError):
    pass


class InvalidGeographicSelection(CharityEcosystemError):
    pass


class InactiveActivityCategory(CharityEcosystemError):
    pass


class UnauthorizedOrganizationAccess(CharityEcosystemError):
    pass
