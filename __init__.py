# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The Great Egg Hunt: a voice adventure for ovos-skill-adventure.

The golden Voice Egg has been stolen by Cloud, a company that wants every
voice to go through its servers. Get it back - past the plugin market, the
translators' tower and the privacy maze - while Cloud's sugary advertising
voice keeps asking you to accept the terms. The adventure is data
(adventure.json, locale/<lang>/adventure.json, pictures/*.svg);
ovos-skill-adventure finds it through the entry point "ovos.adventure" and
plays it.
"""
from pathlib import Path


def folder():
    """Where the adventure's files are."""
    return Path(__file__).resolve().parent
