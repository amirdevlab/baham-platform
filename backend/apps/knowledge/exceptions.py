class KnowledgeError(ValueError):
    """Base domain exception for the Knowledge module."""


class ContentNotFound(KnowledgeError):
    pass


class UnauthorizedContentSubmission(KnowledgeError):
    pass


class UnauthorizedContentAccess(KnowledgeError):
    pass


class ContentAlreadyUnderReview(KnowledgeError):
    pass


class VersionNotPendingReview(KnowledgeError):
    pass


class ContentDeleted(KnowledgeError):
    pass


class InactiveTagSelected(KnowledgeError):
    pass


class DuplicateBookmark(KnowledgeError):
    pass


class ContentNotPublished(KnowledgeError):
    pass
