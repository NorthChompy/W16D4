select
    PlaylistId as playlist_id,
    Name       as nome_playlist
from {{ source('chinook', 'Playlist') }}