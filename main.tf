terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.2"
    }
  }
}

provider "docker" {}

resource "docker_image" "app_image" {
  name = "maxabram/progression-bilet23:latest"
}

resource "docker_container" "app_container" {
  name  = "progression-bilet23-tf"
  image = docker_image.app_image.image_id
  ports {
    internal = 5000
    external = 5001
  }
  restart = "always"
}
