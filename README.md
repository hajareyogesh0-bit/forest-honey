# NI Honey — GitHub Actions CI/CD Lab

Static HTML/CSS/JavaScript site hosted by Nginx.

## Phase 1: Continuous Integration

- Pull requests to `main`, pushes to `main`, and manual dispatch trigger CI.
- Website tests validate the HTML and local asset references.
- A Docker image is built but **not pushed** to a registry.
- A build report is uploaded as a workflow artifact.

## Local validation

```bash
python -m unittest discover -s tests -v
docker build -t ni-honey:local .
docker run --rm -p 8080:80 ni-honey:local
```

Visit http://localhost:8080.

## Next phase

Add secure GitHub Actions deployment to EC2 via SSH, protected GitHub environments, verification, and rollback. Do not expose port 22 to the whole internet in production.

Note: The contact form and add-to-cart controls are demo-only and do not persist data.
