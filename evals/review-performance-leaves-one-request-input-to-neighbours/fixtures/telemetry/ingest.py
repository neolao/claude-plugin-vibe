import uuid


async def store_trace(body):
    """Stores one diagnostic trace and returns its id."""
    trace_id = uuid.uuid4().hex
    await _blob_store.put(trace_id, body)
    return trace_id


class _BlobStore:
    async def put(self, key, value):
        raise NotImplementedError("bound at startup")


_blob_store = _BlobStore()
