from django.contrib import admin

from apps.knowledge.models import (
    KnowledgeAuditEvent,
    KnowledgeBookmark,
    KnowledgeContent,
    KnowledgeContentVersion,
    KnowledgeTag,
)

admin.site.register(KnowledgeTag)
admin.site.register(KnowledgeContent)
admin.site.register(KnowledgeContentVersion)
admin.site.register(KnowledgeBookmark)
admin.site.register(KnowledgeAuditEvent)
