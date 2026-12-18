
import geodepy

geodepy.name = "Robots Directional Rotation Port"
geodepy.id = "occularpixel.robots_directional_rotation_port"
geodepy.desc = "Makes robot and spider rotation behave like swing or ship. Port of lil2kki's original mod."
geodepy.version = "v1.0.0"
geodepy.developer = "OccularPixel"
geodepy.icon = "resources/logo.png"

geodepy.geode = "6.1.0"
geodepy.gd = {
    "win": "2.2091"
}

geodepy.settings = [
    {
        "id": "Use bird rotation",
        "name": "Use bird rotation",
        "description": "Use bird rotation instead of swing rotation.",
        "type": "bool",
        "default": False
    },
    {
        "id": "For all game modes",
        "name": "For all game modes",
        "description": "Apply swing rotation in every game mode.",
        "type": "bool",
        "default": False
    },
    {
        "id": "Don't care if is On Ground",
        "name": "Don't care if is On Ground",
        "description": "Apply rotation even while the player is on the ground.",
        "type": "bool",
        "default": False
    },
    {
        "id": "Delta Multiplier",
        "name": "Delta Multiplier",
        "description": "Controls the rotation intensity.",
        "type": "float",
        "default": 1.0,
        "min": 0.0,
        "max": 10.0,
        "controls": {
            "input": True,
            "arrows": True,
            "arrow-step": 0.01,
            "slider": True,
            "slider-step": 0.001
        }
    },
    {
        "id": "Global Delta Multiplier",
        "name": "Global Delta Multiplier",
        "description": "Controls the rotation intensity for other game modes.",
        "type": "float",
        "default": 1.0,
        "min": 0.0,
        "max": 10.0,
        "controls": {
            "input": True,
            "arrows": True,
            "arrow-step": 0.01,
            "slider": True,
            "slider-step": 0.001
        }
    }
]


@geodepy.hook(
    "PlayerObject",
    "updateRotation",
    parameters=["float"],
    call_original=False
)
def update_rotation(p0):

    geodepy.cpp("""
    const bool allGameModes =
        Mod::get()->getSettingValue<bool>("For all game modes");

    const bool ignoreGround =
        Mod::get()->getSettingValue<bool>("Don't care if is On Ground");

    const bool useBird =
        Mod::get()->getSettingValue<bool>("Use bird rotation");

    const double deltaMultiplier =
        Mod::get()->getSettingValue<double>("Delta Multiplier");

    const double globalDeltaMultiplier =
        Mod::get()->getSettingValue<double>("Global Delta Multiplier");

    if ((m_isRobot || m_isSpider || allGameModes) &&
        !(m_isOnGround && !ignoreGround)) {

        auto wasSwing = m_isSwing;
        auto wasBird = m_isBird;

        if (useBird)
            m_isBird = true;
        else
            m_isSwing = true;

        PlayerObject::updateRotation(p0 * deltaMultiplier);

        m_isSwing = wasSwing;
        m_isBird = wasBird;

        return;
    }

    PlayerObject::updateRotation(p0 * globalDeltaMultiplier);
    """)


@geodepy.on_load
def on_load():
    geodepy.log("Robots Directional Rotation loaded!")
