"""Bucket-scoped access to VaultFile rows.

``FileHelper(bucket_name)`` binds to one bucket and its owner; every lookup
below is filtered by both, so a key is only unique within that pair.
"""
import secrets
import string

from django.utils.text import slugify

from vault.models import Bucket, VaultFile

_SUFFIX_ALPHABET = string.ascii_lowercase
_SUFFIX_LENGTH = 3


class FileHelper:
    """Create, read, update and delete files in a single vault bucket."""

    def __init__(self, bucket_name: str):
        self.bucket = self._resolve_bucket(bucket_name)
        self.owner = self.bucket.owner

    @staticmethod
    def _resolve_bucket(bucket_name: str) -> Bucket:
        bucket = Bucket.objects.filter(name=bucket_name).first()
        if bucket is None:
            raise Bucket.DoesNotExist(f"Bucket '{bucket_name}' does not exist")
        return bucket

    def _scoped(self):
        """All files of this helper's owner in this helper's bucket."""
        return VaultFile.objects.filter(owner=self.owner, bucket=self.bucket)

    # -- keys ---------------------------------------------------------------

    @staticmethod
    def _short_hash(length: int = _SUFFIX_LENGTH) -> str:
        return "".join(secrets.choice(_SUFFIX_ALPHABET) for _ in range(length))

    def file_exists(self, key: str) -> bool:
        return self._scoped().filter(key=key).exists()

    def generate_unique_key(self, uploaded_file) -> str:
        """``<slug of the file name>-<3 random letters>``, retried until free."""
        stem = slugify(uploaded_file.name)
        while True:
            candidate = f"{stem}-{self._short_hash()}"
            if not self.file_exists(candidate):
                return candidate

    # -- CRUD ---------------------------------------------------------------

    def save_file(self, uploaded_file):
        """Store ``uploaded_file`` under a fresh key and return the VaultFile."""
        return VaultFile.objects.create(
            owner=self.owner,
            bucket=self.bucket,
            key=self.generate_unique_key(uploaded_file),
            title=uploaded_file.name,
            file=uploaded_file,
        )

    def get_file(self, key: str):
        return self._scoped().filter(key=key).first()

    def list_files(self):
        return self._scoped()

    def update_file(self, key: str, new_file_content):
        """Replace the stored content; ``None`` when the key is unknown."""
        vault_file = self.get_file(key)
        if vault_file is None:
            return None
        vault_file.file = new_file_content
        vault_file.save()
        return vault_file

    def delete_file(self, key: str) -> bool:
        """Delete the file; ``False`` when the key is unknown."""
        vault_file = self.get_file(key)
        if vault_file is None:
            return False
        vault_file.delete()
        return True
