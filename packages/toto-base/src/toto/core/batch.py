"""Run one operation over many objects and report each outcome separately.

A failure on one object never stops the others: ``BatchAction.run`` collects
results and exceptions side by side, and ``display_messages`` turns them into
Django admin messages (one per failure, then the totals).
"""
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Tuple


@dataclass
class BatchActionResult:
    success: List[Any] = field(default_factory=list)
    failed: List[Tuple[Any, Exception]] = field(default_factory=list)

    @property
    def success_count(self) -> int:
        return len(self.success)

    @property
    def failed_count(self) -> int:
        return len(self.failed)

    @property
    def success_titles(self) -> List[str]:
        return list(map(str, self.success))

    @property
    def failed_titles(self) -> List[str]:
        return [str(item) for item, _error in self.failed]

    @property
    def errors(self) -> Dict[str, str]:
        return dict((str(item), str(error)) for item, error in self.failed)


class BatchAction:
    def __init__(self, queryset: Iterable[Any]):
        self.queryset = queryset

    def run(self, operation: Callable[[Any], Any]) -> BatchActionResult:
        outcome = BatchActionResult()
        for item in self.queryset:
            try:
                value = operation(item)
            except Exception as error:  # each item stands or falls alone
                outcome.failed.append((item, error))
            else:
                outcome.success.append(value)
        return outcome

    @staticmethod
    def display_messages(result: BatchActionResult, message_user, request,
                         verb: str = "processed") -> None:
        """Send one error per failure, then an info total and a warning total."""
        def say(text: str, level: str) -> None:
            message_user(request, text, level=level)

        for title, error in result.errors.items():
            say(f"❌ Failed to {verb} '{title}': {error}", "error")

        if result.success_count:
            names = ", ".join(result.success_titles)
            say(f"✅ {verb.capitalize()} {result.success_count} item(s): {names}", "info")

        if result.failed_count:
            say(f"⚠️ {result.failed_count} item(s) failed to {verb}.", "warning")
