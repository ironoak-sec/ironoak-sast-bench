package com.acme.config

import org.yaml.snakeyaml.LoaderOptions
import org.yaml.snakeyaml.Yaml
import org.yaml.snakeyaml.constructor.SafeConstructor

class PipelineConfigSafeLoader {
    fun parseWorkflow(untrustedYaml: String): Any {
        val yaml = Yaml(SafeConstructor(LoaderOptions()))
        return yaml.load(untrustedYaml)
    }
}
