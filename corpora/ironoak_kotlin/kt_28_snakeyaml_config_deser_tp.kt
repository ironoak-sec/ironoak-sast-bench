package com.acme.config

import org.yaml.snakeyaml.Yaml

class PipelineConfigLoader {
    fun parseWorkflow(untrustedYaml: String): Any {
        val yaml = Yaml()
        return yaml.load(untrustedYaml)
    }
}
