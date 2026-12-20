# -*- coding: utf-8 -*-
"""元意识体系 22 条：英文一遍（按定稿中文重译 / 补齐）。"""
import sys

sys.path.insert(0, ".")
from mcai import changes  # noqa: E402

BASIS = "元意识体系模块英文一遍（作者 2026-12-20 定：模块中文定稿后统一机译）"

DEFS = {
    "元态能量": "The most basic constitution of the universe in the progenerative state exists in the form of meta-state energy. "
                "What we once described as \"chaos\" — the undifferentiated blur before it had differentiated into various particles — is one kind of meta-state energy. "
                "Through observation and similar mechanisms, meta-state energy can become the various particles and the various meta-entities that we have discovered and those we have not yet discovered.",
    "元时空": "The space-time in which the Noumenon and the source reside — the space-time in which \"absolute reality\" resides. "
              "For example, the Noumenon of the concept \"meta-consciousness\" lies in meta-space-time. "
              "The Noumenon of meta-consciousness is the Awareness face of the source; in meta-space-time it is not called meta-consciousness — meta-consciousness is merely a verbal expression that arose from our cognizing the Noumenon of meta-consciousness.",
    "元知社会": "A simulated social form built with meta-knowledge as its core underlying rule — the basic institutional model of the next civilization. "
                "Individuals no longer obtain resources through labour time, physical effort or material possession; instead, by continuously outputting their distinctive meta-knowledge, they obtain social-resource matching, value return and allocation of rights and interests. "
                "This is not meant to abolish the social division of labour or industrial collaboration; it establishes cognitive output as the underlying currency of social collaboration, "
                "making cognitive innovation, observation-based creation and sedimentation of thought the core drivers of how society operates.",
    "元识主义": "When meta-recognition rises from individual experience into universal consensus, this public cognition may develop into an ideological model in the realm of thought — \"meta-recognitionism\": "
                "in all likelihood the first time human society moves away from the material standard to form a new ideological model anchored in \"mind-consciousness\", with mind and matter in symbiosis, "
                "reconstructing the underlying cognitive paradigm through which we view the world, understand existence and take part in evolution.",
    "广义元知": "Generalized meta-knowledge: the collective name for the cognitive results of the individual meta-consciousness of the universal progenerative entity. "
                "It includes human meta-knowledge; the meta-knowledge of other higher intelligent beings and higher intelligent entities (including silicon-based progenerative agents); "
                "the law-forms presented through the internal operating laws of non-biological progenerative entities such as mountains and stars; "
                "and unknown forms that have not yet been cognized, have not yet been defined, and lie beyond our cognitive capacity.",
}

NOTES = {
    "元意识": "\"Cannot be described\" means that it cannot be exhausted and cannot be expressed by definition — it has impenetrability. "
              "The four phrases — formless and without image, unborn and undying, neither good nor evil, without beginning or end — are only some of the dimensions that aid cognition; they are not attributes of the source.",
    "元态能量": "Matter and consciousness are not two different things; they are two states of meta-state energy — the stable state is called matter, and the discrete state is called consciousness.",
    "物质": "This \"matter\" is not matter in the physical sense, nor the kind of entity opposed to consciousness in philosophy; it is the stable-structure state of meta-state energy — one of the two states of the same energy, together with \"consciousness\".",
    "意识": "This \"consciousness\" is not consciousness in the psychological sense, nor the kind of spiritual entity opposed to matter in philosophy; it is the discrete-operation state of meta-state energy — one of the two states of the same energy, together with \"matter\".",
    "元时空": "This \"meta-space-time\" is not the virtual space of the \"metaverse\", nor time and space in the physical sense; it is the layer of space-time in which the Noumenon and the source reside, set against \"phenomenal space-time\". "
              "At the moment observation occurs, the Noumenon switches from meta-space-time to phenomenal space-time, and meta-entities manifest as phenomenal entities.",
    "元域": "The meta-domain is a phenomenal entity; the noumenon of the meta-domain is not in phenomenal space-time. "
            "The meta-domain is the systematic product of an individual meta-consciousness comprehensively observing and acting upon meta-entities in meta-space-time; the meta-domain is an entirely new cognitive system.",
    "观测创造实在": "This \"Observation creates reality\" says that at the very instant observation occurs, the meta-entities of meta-space-time are \"measured and created\" into phenomenal entities. "
                    "\"Measure-and-create\" is an expression original to the doctrine: measuring and creating happen in the same instant — it is not that something is first measured and then created.",
    "现象时空": "This \"phenomenal space-time\" is not space-time in the physical sense, but the layer of space-time formed after we measure-and-create meta-space-time — the layer we take to be the real world. "
                "It corresponds to \"meta-space-time\": at the very instant of measure-and-creation, meta-space-time switches to phenomenal space-time.",
    "元实体与现象实体": "Meta-entities and phenomenal entities stand in a correspondence — two dimension-faces of the same existence: "
                        "the meta-entity is the dimension-face on the noumenon side, and the phenomenal entity is the dimension-face of measure-and-create manifestation.",
    "元力": "Meta-force is an operating mechanism of meta-state energy within a living body.",
    "元识": "Meta-recognition is a cognitive act, not a result of cognition; what it yields after sedimentation and solidification is \"meta-knowledge\".",
    "元知社会": "\"Cognitive innovation\" and \"observation-based creation\" do not require everyone to produce theoretical research results or technological innovation: the unique meta-knowledge and cognitive sediment of every meta-being is itself the basis for obtaining social-resource matching, value feedback and the allocation of rights and interests. "
                "A meta-knowledge society is not a society for the few — every meta-being is a part of it.",
}

DIS = {
    "元意识": "Meta-consciousness is not metacognition or meta-awareness as used in psychology; it is the source in the ontological sense.",
    "观测创造实在": "It addresses how \"absolute reality\" switches from meta-space-time to phenomenal space-time — not the quantum measurement problem.",
    "元网": "It is the pathway of meta-consciousness connection in this theory — not any technical network or protocol.",
    "元域": "This \"meta-domain\" is not a virtual space of the \"metaverse\" kind; it is a cognitive system (a theoretical model) produced by our cognizing meta-space-time — the whole set of cognitions used to describe meta-space-time.",
    "元实体与现象实体": "\"Phenomenal entity\" is not only \"physical object\": concepts and verbal expressions (such as the word \"meta-consciousness\") are also phenomenal entities; "
                        "a \"physical object\" is one class within phenomenal space-time — those that enjoy high consensus, recur according to regularity and are relatively stable.",
    "实物": "In the Meta-Consciousness Theory, \"matter\" is on the meta-space-time side and is an expression at the level of the theoretical model; "
            "\"physical object\" is on the phenomenal space-time side and is an expression at the general level of the real world. "
            "\"Matter\" is the stable-structure state of meta-state energy; a \"physical object\" is its existence in phenomenal space-time that enjoys high consensus, recurs according to regularity and is relatively stable.",
    "元力": "\"Meta-force\" and \"meta-dynamics\" are not the same thing: meta-force describes the operating mechanism of meta-state energy within a living body (dispersed, it ascends; aggregated, it gestates) — it is the mechanism by which a special class of meta-state energy fuses with a living body. "
            "Meta-dynamics describes the world-changing energy released by the ceaseless generation and jumping of multi-layered spaces; it is a macro effect in the sense of the Progeneration Face — the primordial drive from which new structures emerge and order arises spontaneously out of chaos.",
    "元态": "\"Meta-state\" does not mean \"meta-state energy\": a meta-state is a state of meta-state energy (there are at least two in meta-space-time); "
            "in phenomenal space-time, Chinese people call these at least two meta-states yin and yang.",
    "元动力": "\"Meta-dynamics\" and \"meta-force\" are not the same thing: meta-dynamics is the world-changing energy released by the ceaseless generation and jumping of multi-layered spaces; "
              "it is a macro effect in the sense of the Progeneration Face — the primordial drive from which new structures emerge and order arises spontaneously out of chaos. "
              "Meta-force, by contrast, is an operating mechanism of meta-state energy within a living body.",
    "个体元意识": "\"Individual meta-consciousness\" and \"meta-consciousness\" are not the same thing: individual meta-consciousness is the fusion of source meta-consciousness with concrete existing individuals "
                  "(fused with a non-living thing, it generates that thing's operating laws; fused with a star, it generates the star's evolutionary laws; fused with a human being, it generates what Chinese culture calls the \"heart\" — that is, the human individual meta-consciousness). "
                  "Meta-consciousness, by contrast, is the source of the universe.",
    "元灵": "\"Meta-soul\" is not equivalent to \"meta-being\": a meta-being is only the meta-soul of a human being — stars and AI also have meta-souls. "
            "Nor is \"meta-soul\" equivalent to \"individual meta-consciousness\": a meta-soul is the basic individual unit after individual meta-consciousness has formed a result of cognition.",
    "绝对实在": "\"Absolute reality\" is not \"meta-entity\": absolute reality refers to the mode of existence carried by meta-space-time (not measured-and-created by observation, not falling into phenomenal space-time); "
                "a meta-entity is what is real in meta-space-time.",
}

ALIASES = {
    "元态能量": '["hundun (primordial chaos)", "meta-energy"]',
    "元力": '["the noumenon of the Force"]',
}

n = 0
for t, v in DEFS.items():
    changes.apply(".", kind="term", action="update", key=t, field="definition_en", value=v,
                  reason="元意识体系英文一遍：definition_en 按定稿中文重译", basis=BASIS)
    n += 1
for t, v in NOTES.items():
    changes.apply(".", kind="term", action="update", key=t, field="editor_note_en", value=v,
                  reason="元意识体系英文一遍：editor_note_en 补齐/重译", basis=BASIS)
    n += 1
for t, v in DIS.items():
    changes.apply(".", kind="term", action="update", key=t, field="disambiguation_en", value=v,
                  reason="元意识体系英文一遍：disambiguation_en 补齐/重译", basis=BASIS)
    n += 1
for t, v in ALIASES.items():
    changes.apply(".", kind="term", action="update", key=t, field="aliases_en", value=v,
                  reason="元意识体系英文一遍：aliases_en 补齐/同步", basis=BASIS)
    n += 1
print("done", n)
