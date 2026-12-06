provider "google" {
  project = var.project_id
  region  = var.region
  zone    = var.zone
}

resource "google_compute_instance" "vm_instance" {
  name                      = "terraform-vm"
  machine_type              = var.machine_type
  zone                      = var.zone
  allow_stopping_for_update = true

  labels = {
    environment = "development"
    owner       = "team-terraform"
  }

  boot_disk {
    initialize_params {
      image = "debian-cloud/debian-12"
      size  = 12
    }
  }

  network_interface {
    network = "default"
  }
}

resource "google_storage_bucket" "terraform-lab-bucket" {
  name          = var.bucket_name
  location      = var.region
  force_destroy = true
}