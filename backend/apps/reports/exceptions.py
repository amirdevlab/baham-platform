class ReportsError(ValueError):
    """Base domain exception for the Reports and Transparency module."""


class InvalidAudienceConfiguration(ReportsError):
    pass


class InvalidCategoryAssignment(ReportsError):
    pass


class UnauthorizedContentAccess(ReportsError):
    pass


class ContentDeleted(ReportsError):
    pass
